---
read_when: You publish or cite release v1.0.9 of the Kurrent Pages Benchmark.
---

# Kurrent Pages Benchmark v1.0.9 release notes

Leaderboard and harness release. The benchmark version stays v1.0. No page, ground truth, prompt,
or existing metric changed, and no published score changed. Scores compare directly with v1.0.8.

## Changes since v1.0.8

- **More metrics.** The tables show five more columns (§10, 2026-12-03). Four are new aggregates,
  and one is a count that was already in `leaderboard.json`. They are for reading only; the rank
  order stays the median `cer_norm`.
  - **95 % interval of the median CER.** The 2.5th and 97.5th percentiles of the median over 10,000
    resamples of the 20 source volumes. Pages from one volume share a hand and a scan, so the
    resampling draws whole volumes. Where the intervals of two rows overlap, the order of the two
    rows is not settled.
  - **CER micro.** All character errors divided by all reference characters. Long pages count more
    than short ones, and one runaway output can lift the value above 1.
  - **Word recall.** The share of the reference words that the output also holds, in any order.
  - **Extra words.** The share of the output words that the reference does not hold.
  - **Loop cuts.** The pages whose output stopped at the token limit inside a repetition loop. The
    count was in `leaderboard.json` before; the tables now show it.

- **Kind and size.** `rows.yml` labels each engine with a kind (handwriting model, document OCR
  model, general VLM, or print OCR engine) and a parameter count. The counts are those of the
  Pareto chart: the weights of the pinned revision, from its safetensors metadata or the CRNN
  checkpoint. Closed services and Tesseract have none.

- **Every row rescored.** All 25 rows were scored again from their stored outputs with harness
  v1.0.9. No engine ran again. Every number published in v1.0.8 is unchanged.

- **Scorecard on the website and the Space.** The overall table on kurrentpages.org and on the
  Hugging Face Space has the new columns, sorting by any column, filters for kind, size, and access,
  a bar for each interval, and a detail row per engine with its scores per stratum.

- **Not added.** Three metrics of other leaderboards do not fit this set. Hallucination on blank
  pages: the set has no blank page. Running heads and page numbers: archival pages have few. Columns
  per language: the set has one language, and the strata do that job.

- **Protocol.** §10 logs the new metrics, the rescore, and this release.
