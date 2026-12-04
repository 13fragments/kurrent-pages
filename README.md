# Kurrent Pages Benchmark

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24015417.svg)](https://doi.org/10.5281/zenodo.24015417)

Held-out benchmark for end-to-end transcription of mixed German historical
documents: Kurrent, Sütterlin, degraded Fraktur, early-modern hands, registers,
and marginalia from 1565 to 1948. An engine gets a raw page image and returns the
page text. The repository holds the preregistered protocol, the public page
manifest, the evaluation harness, the engine adapters, and the leaderboard. It
holds no ground truth: the 53 scored pages are scored offline against a private,
double-keyed transcription.

## Scope

This benchmark evaluates end-to-end transcription from uncropped page images across 53 sealed, double-keyed archival
pages (1565–1948). Only aggregate metrics are published.

- **In scope:** whole-page transcription quality (`cer_norm` and long-`ſ` `cer_dipl`), hard-strata robustness, named
  entity recall, and fabrication checks across open weights, commercial HTR, and dated frontier models.
- **Out of scope:** line-crop evaluation, silent orthographic modernization, redistributing held-out transcriptions, or
  ranking maintainer models as benchmark leader (maintainer entries remain unranked `†`; see
  [disclosure](https://kurrentpages.org/#disclosure)).

## Capability & requirements matrix

| Requirement | Open weights | Commercial HTR | Frontier VLM `‡` |
|---|---|---|---|
| Runs offline locally | Yes (`4M–31B` params) | No (hosted API) | No (vendor CLI / API) |
| Whole-page input | Yes | Yes | Yes |
| Diplomatic long `ſ` preserved | Varies (scored on `cer_dipl`) | Partial (often normalizes `ſ`) | Prompt-guided |
| Sealed unseen ground truth | Yes (`53` pages) | Yes (`53` pages) | Yes (training off) |
| Leaderboard status | Ranked (maintainer `†` unranked) | Ranked (dated run) | Unranked `‡` |

## Pareto trade-offs (ranked engines)

LightOnOCR-HGH (`1.01B`, with image step) anchors the ranked open-model frontier (`0.075` median `cer_norm`, `0.833`
entity recall), while Transkribus German Genius (`0.131`, `0.857`) trades higher CER for slightly higher entity recall.
Text Titan II (`0.169`, `0.857`) has the same entity recall at a higher CER. Maintainer-built models (`†`) stay unranked.

![Ranked open-model accuracy versus parameter count](site/public/assets/pareto_size_cer.png)

Download data: [size vs. CER CSV](site/public/assets/pareto_size_cer.csv) · [PNG](site/public/assets/pareto_size_cer.png) · [SVG](site/public/assets/pareto_size_cer.svg) ·
[recall vs. CER CSV](site/public/assets/pareto_recall_cer.csv) · [PNG](site/public/assets/pareto_recall_cer.png) · [SVG](site/public/assets/pareto_recall_cer.svg)

## How this benchmark differs

- **Diplomatic transcription, with no silent cleanup.** 36 Kurrent and Sütterlin pages were
  independently double-keyed by hand and 17 were keyed by an external or specialist keyer,
  all adjudicated against full-resolution scans with no OCR, HTR, or AI. Original spelling,
  capitalization, dialect, punctuation, and unexpanded abbreviations stay as written; Fraktur
  print keeps long `ſ` in the diplomatic layer (`cer_dipl`). The primary normalized metric
  (`cer_norm`) folds `ſ` to `s` symmetrically on gold and output with no spelling modernization
  and no abbreviation expansion, so models are scored on faithful reading rather than silent
  cleanup. Fabrication rate (`fab_rate`) and `[unleserlich]` abstention are measured directly.
- **The ground truth is sealed.** The transcriptions of the 53 pages are not
  published, and no other transcription of these pages is known to be online.
  No model can have them in its training data. Common Kurrent test sets, such as
  READ 2016 and the Swiss Federal Council minutes test set, publish their
  transcriptions.
- **The pages are broad.** They come from 20 volumes in 10 strata, from 1565 to
  1948: Sütterlin, hard and tidy Kurrent hands, 20th-century Kurrent, degraded
  Fraktur, Latin cursive, tables and registers, marginalia, and pages that mix
  print and handwriting. READ 2016 and the Swiss set each come from one series
  of minutes.
- **The size is standard.** The 53 pages hold about 1,700 lines and 13,000
  words. The READ 2016 test set has 50 pages and 1,140 lines.

**Hugging Face collection:** [German handwriting: Kurrent and Sütterlin](https://huggingface.co/collections/13fragments/german-handwriting-kurrent-and-sutterlin-6afdcf54bc1c33e08c19ac1b)
ties together this benchmark, the open 1B model, its offline GGUF files, the browser demo Space,
and the 26,325-page [Bavarian medical survey](https://huggingface.co/datasets/13fragments/bavarian-physikatsberichte) corpus.

**Release: Kurrent Pages Benchmark v1.0** = ground truth v1.0 + harness tag `v1.0.0` +
`BENCHMARK_PROTOCOL.md` with §10 up to the tag date.
Rows added in later releases were scored with a later harness tag: the rows added in v1.0.4
with `v1.0.4`, in v1.0.5 and v1.0.6 with `v1.0.5`, and in v1.0.7 with `v1.0.7`. Each of these
tags adds opt-in engine settings. For engines without them, the OCR metrics and the public
aggregates use unchanged code.

Release v1.0.8 rescored every row from its stored outputs with tag `v1.0.8`, which changes only the
entity match (protocol §10, 2026-12-01). OCR scores stayed the same. Entity recall does not compare
with earlier releases.

Release v1.0.9 rescored every row with tag `v1.0.9`, which adds four aggregates for reading only:
a 95 % interval of the median CER, a pooled CER, word recall, and extra words (protocol §10,
2026-12-03). Every published number stayed the same, and the rank order still uses the median CER.

| Document | Contents |
|---|---|
| [`leaderboard/LEADERBOARD.md`](leaderboard/LEADERBOARD.md) | per-engine and per-stratum aggregates |
| [kurrentpages.org](https://kurrentpages.org/) | the benchmark website: overview, [leaderboard](https://kurrentpages.org/leaderboard/), and citation; source in [`site/`](site/) |
| [Leaderboard on Hugging Face](https://huggingface.co/spaces/13fragments/kurrent-pages-leaderboard) | the same aggregates as a web page |
| [`SUBMITTING.md`](SUBMITTING.md) | how to get the page images and submit outputs |
| [`practice/`](practice/) | seven public practice pages with transcriptions: test your pipeline and the submission format on your own computer |
| [`BENCHMARK_PROTOCOL.md`](BENCHMARK_PROTOCOL.md) | the frozen protocol and its dated amendment log (§10) |
| [`docs/release/RELEASE_NOTES_v1.0.md`](docs/release/RELEASE_NOTES_v1.0.md) | ground-truth provenance, harness tag, known limits |
| [`CHANGELOG.md`](CHANGELOG.md) | harness changes |

`VISION.md` is retained as a frozen context snapshot because the preregistered
protocol cites its sections; the evolving model plan lives in a private model
repository.

## Repositories

- [`13fragments/kurrent-pages`](https://github.com/13fragments/kurrent-pages): this
  protocol and harness; public.
- The model repository (private): training corpus, synthesis, and model work;
  never receives held-out evaluation assets.
- The private evaluation repository: images, transcriptions, annotations, and
  transcriber operations.
- The archive repository (private): original mixed repository history.

See [docs/REPOSITORY_BOUNDARIES.md](docs/REPOSITORY_BOUNDARIES.md) before moving
data between repositories.

## Quick start

Inspect a single `374 KB` public-domain practice scan (`1829` Kurrent letter) from any directory before downloading the gated evaluation split:

```sh
curl -sLO https://raw.githubusercontent.com/13fragments/kurrent-pages/main/practice/images/P01.jpg
uv run https://huggingface.co/13fragments/kurrent-transcriber-1b/resolve/main/transcribe.py --example --raw
```

Run the local harness checks and page manifest:

```sh
uv sync
uv run pytest
uv run python scripts/check_boundary.py
uv run python -m harness list-pages
```

The private evaluation checkout defaults to the sibling directory
`../benchmark-eval-private`. Override it with `BENCHMARK_EVAL_ROOT`:

```sh
BENCHMARK_EVAL_ROOT=/secure/benchmark-eval-private uv run python -m harness check
```

Gold images, transcriptions, and entity annotations are read from that private
root. Baseline weights stay gitignored under `data/raw/models/`; silver fixtures
may live under `data/dev_silver/`.

Score a stored run and write the public aggregates (no page IDs, page scores, or
text):

```sh
uv run python -m harness report --run-dir evals/own_gold/runs/<id> --aggregates-only --out <dir>
```

## Licence

Copyright 2026 the Kurrent Pages Benchmark authors.

| Path | Licence |
|---|---|
| `harness/`, `scripts/`, `tests/`, `configs/`, `deploy/`, `pyproject.toml`, `uv.lock` | Apache License 2.0 ([`LICENSE`](LICENSE)) |
| `BENCHMARK_PROTOCOL.md`, `VISION.md`, `README.md`, `CHANGELOG.md`, `SUBMITTING.md`, `docs/`, `gold/` (page manifest, source links, hashes), `leaderboard/` | Creative Commons Attribution 4.0 International ([`LICENSE-docs`](LICENSE-docs)) |
| `practice/` | Images and transcriptions keep the licences of their sources (CC0, Public Domain Mark, or CC BY 4.0; see `practice/metadata.csv`). The page list, metadata, entity lists, and our changes: CC BY 4.0 |

The benchmark page images are not in this repository. Each image keeps the
licence of its source record (CC0, Public Domain Mark, or CC BY 4.0), which
`gold/selection.yml` records per page. The gold transcriptions and entity
annotations are not published (protocol §7, §11).

## Citation

Kurrent Pages Benchmark v1.0. Zenodo, 2026. https://doi.org/10.5281/zenodo.24015417

This DOI resolves to the latest release. Release v1.0.0 has
https://doi.org/10.5281/zenodo.24015418.
