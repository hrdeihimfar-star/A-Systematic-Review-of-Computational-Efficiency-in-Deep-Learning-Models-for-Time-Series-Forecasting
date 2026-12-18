#!/usr/bin/env python3
"""Regenerate descriptive outputs; never infer unavailable study-level evidence."""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
WORKBOOK = ROOT / 'data/included_studies_public.xlsx'
AGGREGATES = ROOT / 'data/manuscript_aggregates.json'
WORKBOOK_SHA256 = 'c5b860c0804d1bdba9e5e393055bd700037e306473f90d0cc46a3dc80c5cbd21'
YEAR_MIN, YEAR_MAX = 2018, 2026
COLORS = {'accuracy': '#00776c', 'efficiency': '#245890', 'environment': '#ac4c1a'}
ARTIFACT_LABELS = {'both': 'Both code and data', 'code_only': 'Code only',
                   'dataset_only': 'Dataset only', 'neither_reported': 'Neither reported'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def workbook_years(path, expected_rows):
    require(digest(path) == WORKBOOK_SHA256,
            'Workbook does not match the documented release; review and version changes before analysis.')
    workbook = load_workbook(path, read_only=True, data_only=True)
    try:
        require(workbook.sheetnames == ['Sheet1'], 'Unexpected workbook sheet layout')
        headers, *rows = workbook['Sheet1'].values
    finally:
        workbook.close()
    fields = ['Final_ID', 'DOI', 'Publication_Year']
    require(all(headers.count(name) == 1 for name in fields), 'Missing or duplicated workbook headers')
    indexes = [headers.index(name) for name in fields]
    ids, dois, years = set(), set(), Counter()
    for row_num, row in enumerate(rows, 2):
        if all(value is None for value in row):
            continue
        record, doi, year = (row[i] for i in indexes)
        normalized = str(doi or '').strip().lower()
        require(type(record) is int and record > 0 and record not in ids, f'Invalid or duplicate ID at row {row_num}')
        require(re.fullmatch(r'10\.\d{4,9}/\S+', normalized) and normalized not in dois,
                f'Missing, malformed or duplicate DOI at row {row_num}')
        require(type(year) is int and YEAR_MIN <= year <= YEAR_MAX, f'Invalid year at row {row_num}')
        ids.add(record)
        dois.add(normalized)
        years[year] += 1
    require(ids == set(range(1, expected_rows + 1)), 'Workbook IDs do not match the expected subset')
    return {year: years[year] for year in range(YEAR_MIN, YEAR_MAX + 1)}


def read_aggregates(path):
    data = json.loads(path.read_text(encoding='utf-8'))
    require(data['schema_version'] == 1, 'Unsupported aggregate schema')
    f, a, metrics = (data[k] for k in ('flow', 'artifacts', 'metrics'))
    require(all(type(x) is int and x >= 0 for x in [*f.values(), *a.values()]), 'Invalid aggregate count')
    n = f['efficiency_subset']
    require(0 < n <= f['eligible'] and
            f['identified'] - f['prescreen_retractions'] == f['screened'] and
            f['screened'] - f['screening_exclusions'] == f['full_text_assessed'] and
            f['not_peer_reviewed_empirical_or_eligible_venue'] + f['insufficient_information'] == f['full_text_exclusions'] and
            f['full_text_assessed'] - f['full_text_exclusions'] == f['eligible'] and
            n + f['no_extractable_efficiency'] == f['eligible'], 'Inconsistent retained flow arithmetic')
    require(a.keys() == ARTIFACT_LABELS.keys() and sum(a.values()) == n, 'Invalid artifact categories or sum')
    require(len({label for _, label, _ in metrics}) == len(metrics) and
            set(group for group, _, _ in metrics) == COLORS.keys() and
            all(type(count) is int and 0 <= count <= n for _, _, count in metrics), 'Invalid metric rows')
    return f, a, metrics


def percent(count, denominator):
    return f'{100 * count / denominator:.1f}'


def write_csv(path, header, rows):
    with path.open('w', encoding='utf-8', newline='') as stream:
        out = csv.writer(stream, lineterminator='\n')
        out.writerow(header)
        out.writerows(rows)


def write_tables(out, flow, artifacts, metrics, years):
    n, eligible = flow['efficiency_subset'], flow['eligible']
    write_csv(out / 'publication_year_counts.csv', ['publication_year', 'workbook_records', 'subset_n', 'subset_percent', 'coverage'],
              ((y, c, n, percent(c, n), 'partial under reported June 15 cutoff' if y == YEAR_MAX else 'workbook records only')
               for y, c in years.items()))
    write_csv(out / 'reporting_rates.csv', ['category', 'indicator', 'count', 'subset_n', 'subset_percent', 'eligible_n', 'eligible_percent'],
              ((g, label, c, n, percent(c, n), '' if g == 'accuracy' else eligible,
                '' if g == 'accuracy' else percent(c, eligible)) for g, label, c in metrics))
    write_csv(out / 'code_data_availability.csv', ['category', 'count', 'subset_n', 'subset_percent'],
              ((key, artifacts[key], n, percent(artifacts[key], n)) for key in ARTIFACT_LABELS))
    write_csv(out / 'artifact_marginals.csv', ['indicator', 'count', 'subset_n', 'subset_percent'],
              ((k, c, n, percent(c, n)) for k, c in [
                  ('any_code', artifacts['both'] + artifacts['code_only']),
                  ('any_dataset', artifacts['both'] + artifacts['dataset_only']),
                  ('at_least_one_artifact', n - artifacts['neither_reported'])]))
    write_csv(out / 'prisma_flow_counts.csv', ['retained_stage', 'count'], flow.items())
    write_csv(out / 'efficiency_reporting_status.csv', ['status', 'count', 'eligible_n', 'eligible_percent'],
              ((key, flow[key], eligible, percent(flow[key], eligible)) for key in
               ('efficiency_subset', 'no_extractable_efficiency', 'eligible')))


def render(out, f, a, metrics, years):
    import matplotlib
    matplotlib.use('Agg')
    from matplotlib import pyplot as plt
    from matplotlib.patches import Patch

    def save(fig, name):
        fig.savefig(out / name, dpi=180, facecolor='white')
        plt.close(fig)

    n = f['efficiency_subset']
    fig, ax = plt.subplots(figsize=(8, 4.5), layout='constrained')
    bars = ax.bar([str(y) for y in years], list(years.values()),
                  color=['#245890' if y != YEAR_MAX else '#587786' for y in years])
    bars[-1].set_hatch('//')
    ax.bar_label(bars, padding=3)
    ax.set_ylim(0, max(years.values()) * 1.17)
    ax.set(title=f'Publication years in the bibliographic workbook (N = {n})',
           xlabel='Publication year (2026 partial under the reported June 15 cutoff)', ylabel='Workbook records')
    save(fig, 'year_trend.png')

    fig, ax = plt.subplots(figsize=(9, 7), layout='constrained')
    bars = ax.barh([label for _, label, _ in metrics], [100*c/n for _, _, c in metrics],
                   color=[COLORS[g] for g, _, _ in metrics])
    ax.invert_yaxis()
    ax.bar_label(bars, labels=[f'{percent(c, n)}%' for _, _, c in metrics], padding=4)
    ax.set(xlim=(0, 108), xticks=range(0, 101, 20), xlabel='Reporting rate (%)',
           title=f'Retained reporting tallies: efficiency-reporting subset (N = {n})')
    ax.legend(handles=[Patch(color=color, label=group.title()) for group, color in COLORS.items()],
              loc='lower right')
    save(fig, 'reporting_rates.png')

    fig, ax = plt.subplots(figsize=(8, 4.5), layout='constrained')
    nums = [a[key] for key in ARTIFACT_LABELS]
    bars = ax.bar(list(ARTIFACT_LABELS.values()), nums, color='#245890')
    ax.bar_label(bars, labels=[f'{c} ({percent(c, n)}%)' for c in nums], padding=3)
    ax.set(ylim=(0, max(nums) * 1.2), ylabel='Studies',
           title=f'Retained code and data availability tallies (N = {n})')
    save(fig, 'code_data_availability.png')

    fig, ax = plt.subplots(figsize=(11, 7), layout='constrained')
    ax.set(xlim=(0, 1), ylim=(0, 1), title='Study selection and analytic populations (retained tallies)')
    ax.axis('off')

    def box(x, y, text, color='#e7eff8'):
        ax.text(x, y, text, ha='center', va='center', fontsize=10, zorder=3,
                bbox=dict(boxstyle='round,pad=0.55', facecolor=color, edgecolor='#345268'))

    def arrow(start, finish):
        ax.annotate('', xy=finish, xytext=start, arrowprops=dict(arrowstyle='->', color='#345268'))

    box(.30, .89, f"Identified records (n = {f['identified']:,})\nSource-specific counts not verified")
    box(.30, .71, f"Records screened (n = {f['screened']:,})")
    box(.30, .53, f"Full-text articles assessed (n = {f['full_text_assessed']:,})")
    box(.30, .35, f"Eligible studies (n = {f['eligible']:,})\nStudy-level prevalence denominator", '#dcf0e8')
    box(.76, .89, f"Prescreening retractions (n = {f['prescreen_retractions']:,})", '#f7ede2')
    box(.76, .71, f"Screening exclusions (n = {f['screening_exclusions']:,})", '#f7ede2')
    box(.76, .53, f"Full-text exclusions (n = {f['full_text_exclusions']:,})\n"
        f"{f['not_peer_reviewed_empirical_or_eligible_venue']} study or venue type; {f['insufficient_information']} insufficient detail", '#f7ede2')
    box(.25, .13, f"Extractable efficiency metric (n = {n:,})\nMetric-level analysis subset", '#dcf0e8')
    box(.75, .13, f"No extractable efficiency metric (n = {f['no_extractable_efficiency']:,})\nStill eligible; not in metric-level analysis", '#dcf0e8')
    for y, bottom, left, right in ((.89, .71, .442, .617), (.71, .53, .411, .621), (.53, .35, .455, .612)):
        arrow((.30, y - .052), (.30, bottom + .054))
        arrow((left, y), (right, y))
    arrow((.30, .295), (.25, .183))
    arrow((.34, .296), (.70, .183))
    save(fig, 'prisma_flow_diagram_final.png')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'build', help='output directory (default: build/)')
    parser.add_argument('--tables-only', action='store_true', help='skip PNG generation')
    args = parser.parse_args()
    try:
        flow, artifacts, metrics = read_aggregates(AGGREGATES)
        years = workbook_years(WORKBOOK, flow['efficiency_subset'])
        args.output.mkdir(parents=True, exist_ok=True)
        write_tables(args.output, flow, artifacts, metrics, years)
        if not args.tables_only:
            render(args.output, flow, artifacts, metrics, years)
        provenance = {
            'inputs': {path.name: digest(path) for path in (WORKBOOK, AGGREGATES)},
            'workbook_derived': ['publication_year_counts.csv'] + ([] if args.tables_only else ['year_trend.png']),
            'other_outputs': 'All other tables and figures are redraws or arithmetic on retained manuscript aggregates, not validated against study-level records.',
            'plots_generated': not args.tables_only,
        }
        (args.output / 'provenance.json').write_text(json.dumps(provenance, indent=2) + '\n', encoding='utf-8')
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.exit(1, f'error: {exc}\n')
    print(f'Wrote descriptive outputs to {args.output}')


if __name__ == '__main__':
    main()
