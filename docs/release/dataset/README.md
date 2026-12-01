---
pretty_name: Kurrent Pages Benchmark v1.0 page images
license: other
license_name: per-image-source-licences-with-evaluation-only-access-terms
license_link: https://github.com/13fragments/kurrent-pages/blob/main/docs/release/dataset/TERMS.md
language:
  - de
  - la
task_categories:
  - image-to-text
tags:
  - benchmark
  - handwritten-text-recognition
  - htr
  - ocr
  - handwriting
  - historical-documents
  - kurrent
  - suetterlin
  - fraktur
  - digital-humanities
size_categories:
  - n<1K
viewer: false
extra_gated_heading: "Evaluation-only access"
extra_gated_prompt: >-
  These are the held-out test pages of the Kurrent Pages Benchmark v1.0. You may use them
  only to evaluate an engine. Do not train, fine-tune, or select a model on them;
  do not redistribute them; do not publish transcriptions, engine outputs, or
  per-page scores of these pages. Full terms: https://github.com/13fragments/kurrent-pages/blob/main/docs/release/dataset/TERMS.md
extra_gated_fields:
  Name: text
  Affiliation: text
  Engine or project to evaluate: text
  I accept the evaluation-only access terms: checkbox
extra_gated_button_content: "Accept terms and request access"
---

# Kurrent Pages Benchmark v1.0 page images

The 53 scored page images of the Kurrent Pages Benchmark v1.0 held-out set: German
historical handwriting and print from 1565 to 1948 (Kurrent, Sütterlin,
degraded Fraktur, early-modern hands, Latin cursive, registers, marginalia).
Use them to run an engine end to end, page image in, text out, and submit the
outputs for scoring.

- Benchmark website, with the leaderboard and citation:
  [kurrentpages.org](https://kurrentpages.org/)
- Benchmark repository, protocol, harness, and leaderboard:
  [13fragments/kurrent-pages](https://github.com/13fragments/kurrent-pages)
- Leaderboard as a web page:
  [13fragments/kurrent-pages-leaderboard](https://huggingface.co/spaces/13fragments/kurrent-pages-leaderboard)
- Collection (benchmark, open 1B model, offline GGUF, demo Space, worked archive corpus):
  [German handwriting: Kurrent and Sütterlin](https://huggingface.co/collections/13fragments/german-handwriting-kurrent-and-sutterlin-6afdcf54bc1c33e08c19ac1b)
- How to submit: [`SUBMITTING.md`](https://github.com/13fragments/kurrent-pages/blob/main/SUBMITTING.md).
  Send the outputs to `kurrent-pages@13fragments.com`.
- Ground truth and entity annotations are **not** published. Scoring happens
  offline against the private ground truth; only aggregates are published.

- **Scope:** uncropped held-out archival pages (`1565–1948`) for end-to-end engine benchmarking. Out of scope: training
  or validation use (strict evaluation-only terms), line-cropped inputs, silent spelling modernization, and ranking
  maintainer models as benchmark leader (`†` entries stay unranked).

**Try your pipeline on one tiny (`374 KB`) public-domain practice page before downloading this gated split:**

```sh
curl -sLO https://raw.githubusercontent.com/13fragments/kurrent-pages/main/practice/images/P01.jpg
```

See all [7 public practice pages](https://github.com/13fragments/kurrent-pages/tree/main/practice), the
[Pareto trade-off charts on kurrentpages.org](https://kurrentpages.org/#results) ([size CSV](https://kurrentpages.org/assets/pareto_size_cer.csv),
[recall CSV](https://kurrentpages.org/assets/pareto_recall_cer.csv)), and the full capability matrix on the
[benchmark repository](https://github.com/13fragments/kurrent-pages#capability--requirements-matrix).

## How this benchmark differs

- **Diplomatic transcription, with no silent cleanup.** 36 Kurrent and Sütterlin pages were
  double-keyed by hand and 17 keyed by an external or specialist keyer against full-resolution
  scans, with no OCR, HTR, or AI. Original spelling, capitalization, dialect, and unexpanded
  abbreviations stay as written; Fraktur print preserves long `ſ` (`cer_dipl`), and `cer_norm`
  folds `ſ` to `s` symmetrically with no modernization, alongside `fab_rate` and `[unleserlich]` checks.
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

## Contents

| Path | Contents |
|---|---|
| `images/<page ID>.jpg` | processed single pages at native resolution: spreads split to the scored side, facing-page slivers cropped, no other preprocessing |
| `metadata.csv` | page ID, primary stratum, all strata, period, licence, source collection |
| `SHA256SUMS` | SHA-256 of every image; the same hashes as `gold/v1_pages.sha256` in the benchmark repository |
| `TERMS.md` | access terms |

Check the images before a run:

```sh
shasum -a 256 -c SHA256SUMS
```

Pages per primary stratum: suetterlin 13, ugly_kurrent 12,
twentieth_century_kurrent 6, degraded_fraktur 5, nineteenth_c_civilian 5,
mixed_print_handwriting 3, table_registry 3, latin_cursive_1940s 2,
marginalia 2, tidy_kurrent 2. The two unscored annex pages of the protocol are
not in this dataset.

## Licences and attribution

Each image keeps the licence of its source record (`metadata.csv`): CC0 (29
pages), Public Domain Mark (22 pages), CC BY 4.0 (2 pages). The access terms add
conditions for access through this repository; they do not relicense any image.

CC BY 4.0 attribution: Badische Landesbibliothek Karlsruhe, K 3228,1,
`https://nbn-resolving.de/urn:nbn:de:bsz:31-20456`, licensed under CC BY 4.0.
The images in this dataset are cropped single pages of that record.

Source collections and the selection record of every page are in
`gold/selection.yml` and `gold/candidates.yml` of the benchmark repository.

## Citation

Cite the benchmark release: Kurrent Pages Benchmark v1.0. Zenodo, 2026.
https://doi.org/10.5281/zenodo.24015417
