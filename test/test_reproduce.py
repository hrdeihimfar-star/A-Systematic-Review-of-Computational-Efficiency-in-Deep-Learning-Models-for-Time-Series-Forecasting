import csv
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('reproduce', ROOT / 'scripts/reproduce.py')
reproduce = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(reproduce)


class ReproducibilityTests(unittest.TestCase):
    def test_year_counts(self):
        self.assertEqual(reproduce.workbook_years(reproduce.WORKBOOK, 202),
                         dict(zip(range(2018, 2027), (0, 1, 3, 5, 7, 12, 32, 101, 41))))

    def test_reject_modified_workbook(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'modified.xlsx'
            path.write_bytes(reproduce.WORKBOOK.read_bytes() + b'changed')
            with self.assertRaisesRegex(ValueError, 'documented release'):
                reproduce.workbook_years(path, 202)

    def test_reject_inconsistent_flow(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'broken.json'
            data = json.loads(reproduce.AGGREGATES.read_text(encoding='utf-8'))
            data['flow']['identified'] += 1
            path.write_text(json.dumps(data), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'flow arithmetic'):
                reproduce.read_aggregates(path)

    def test_full_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            result = subprocess.run([sys.executable, str(SPEC.origin), '--output', directory],
                                    capture_output=True, text=True, check=True)
            self.assertFalse(result.stderr, result.stderr)
            self.assertEqual(len(list(out.glob('*.csv'))), 6)
            with (out / 'reporting_rates.csv').open(newline='', encoding='utf-8') as stream:
                rates = {r['indicator']: r for r in csv.DictReader(stream)}
            self.assertEqual(len(rates), 17)
            self.assertEqual(rates['MAE']['eligible_percent'], '')
            self.assertEqual(rates['MAE']['eligible_n'], '')
            self.assertEqual((rates['Training time']['subset_percent'], rates['Training time']['eligible_percent']),
                             ('74.8', '52.8'))
            with (out / 'artifact_marginals.csv').open(newline='', encoding='utf-8') as stream:
                marginals = {r['indicator']: r['count'] for r in csv.DictReader(stream)}
            self.assertEqual(marginals, {'any_code': '49', 'any_dataset': '99', 'at_least_one_artifact': '131'})
            self.assertEqual({p.name for p in out.glob('*.png')}, {
                'year_trend.png', 'reporting_rates.png', 'code_data_availability.png', 'prisma_flow_diagram_final.png'})
            for image in out.glob('*.png'):
                self.assertTrue(image.read_bytes().startswith(b'\x89PNG\r\n\x1a\n'))
            manifest = json.loads((out / 'provenance.json').read_text(encoding='utf-8'))
            self.assertEqual(manifest['inputs']['included_studies_public.xlsx'], reproduce.WORKBOOK_SHA256)
            self.assertTrue(manifest['plots_generated'])

    def test_tables_only(self):
        with tempfile.TemporaryDirectory() as directory:
            subprocess.run([sys.executable, str(SPEC.origin), '--tables-only', '--output', directory],
                           capture_output=True, text=True, check=True)
            out = Path(directory)
            self.assertEqual(len(list(out.glob('*.csv'))), 6)
            self.assertEqual(list(out.glob('*.png')), [])
            self.assertFalse(json.loads((out / 'provenance.json').read_text(encoding='utf-8'))['plots_generated'])


if __name__ == '__main__':
    unittest.main()
