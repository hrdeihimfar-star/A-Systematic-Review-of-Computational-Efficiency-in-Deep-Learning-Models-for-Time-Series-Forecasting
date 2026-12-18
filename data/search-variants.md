# Documentary search variants — execution unverified

These three formulations are transcriptions from the manuscript record, with indentation normalized. The labels identify where each formulation appeared, **not** that it ran or that it produced the retained screened set. The exact platform settings and source counts cannot be inferred. No no-efficiency-block IEEE Xplore formulation was retained. Do not use the differences between the Scopus variants to estimate the effect of the efficiency block: their vocabulary, proximity rules and limits also differ.

## Scopus: Methods variant (no mandatory efficiency block)

```text
TITLE-ABS-KEY (
  ("deep learning" OR "neural network*" OR "RNN" OR "LSTM" OR
   "GRU" OR "transformer" OR "attention mechanism" OR "CNN")
  AND
  ("time series" OR "temporal" OR "forecasting" OR "prediction")
)
AND PUBYEAR > 2017 AND PUBYEAR < 2027
AND (DOCTYPE(ar) OR DOCTYPE(cp))
AND LANGUAGE(english)
```

## Scopus: earlier appendix variant (mandatory efficiency block)

```text
TITLE-ABS-KEY (
(
("deep learning" OR LSTM OR GRU OR TCN OR Transformer* OR "convolutional neural")
W/4
("time series" OR "time-series" OR timeseries OR forecasting OR "forecast model*")
)
AND
(
(FLOPs OR MACs OR latency OR "inference time" OR "training time" OR "model size" OR "parameter count" OR "memory usage" OR "energy consumption" OR "computational efficiency")
OR
("efficiency" W/4 (model OR forecasting OR training OR inference))
)
)
AND PUBYEAR > 2017
AND PUBYEAR < 2027
AND LIMIT-TO ( LANGUAGE , "English" )
```

## IEEE Xplore: earlier appendix variant (mandatory efficiency block)

```text
(
("All Metadata":"time series forecasting"
OR
"All Metadata":"time series prediction")
)
AND
(
"All Metadata":"deep learning"
OR
"All Metadata":"LSTM"
OR
"All Metadata":"GRU"
OR
"All Metadata":"Transformer"
OR
"All Metadata":"attention"
)
AND
(
"All Metadata":"efficiency"
OR
"All Metadata":"computational cost"
OR
"All Metadata":"training time"
OR
"All Metadata":"inference time"
OR
"All Metadata":"FLOPs"
OR
"All Metadata":"memory usage"
)
```

## Proposed new search — not executed

A new search for reporting prevalence would use a forecasting plus deep-learning base query without a mandatory efficiency block. To test that block, add it to the **same** base query with identical database fields and limits, run both in the same session, verify record-level nesting, and track citation chaining separately. Preserve dated execution histories, exact applied filters, per-source counts, raw exports and record-to-screening linkage. Distinguish the actual rerun date from the publication cutoff. This would be new evidence, not a reconstruction of the historical search.
