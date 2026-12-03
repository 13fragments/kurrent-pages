---
title: Kurrent Pages Leaderboard
emoji: 📊
colorFrom: indigo
colorTo: blue
sdk: static
pinned: true
license: cc-by-4.0
short_description: HTR leaderboard for German Kurrent and Sütterlin pages
tags:
  - leaderboard
  - benchmark
  - htr
  - ocr
  - handwritten-text-recognition
  - historical-documents
  - kurrent
---

# Kurrent Pages Leaderboard

The leaderboard of the Kurrent Pages Benchmark v1.0: 53 held-out pages of German
handwriting and print from 1565 to 1948.

The ground truth is diplomatic and sealed. 36 Kurrent and Sütterlin pages were
double-keyed by hand and 17 were keyed by an external or specialist keyer against
full-resolution scans with no OCR, HTR, or AI. Original spelling, dialect,
unexpanded abbreviations, and long `ſ` in Fraktur print stay as written (`cer_dipl`);
the primary normalized metric (`cer_norm`) folds `ſ` to `s` symmetrically with no
spelling modernization or abbreviation expansion. Because the transcriptions are
unpublished, no model can have them in its training data. The pages come from 20
volumes in 10 strata. With about 1,700 lines, the set is as large as the READ 2016
test set, which publishes its transcriptions and comes from one series of minutes.

The page loads `leaderboard/leaderboard.json` from
<https://github.com/13fragments/kurrent-pages> at view time. To change the rows,
change that file. This Space needs no rebuild.

- Benchmark website: <https://kurrentpages.org/>
- Benchmark, protocol, and harness: <https://github.com/13fragments/kurrent-pages>
- Hugging Face collection (benchmark, 1B model, GGUF, demo Space, Bavarian survey corpus):
  <https://huggingface.co/collections/13fragments/german-handwriting-kurrent-and-sutterlin-6afdcf54bc1c33e08c19ac1b>
- Page images (gated, evaluation only): <https://huggingface.co/datasets/13fragments/kurrent-pages-v1>
- Citation: <https://doi.org/10.5281/zenodo.24015417>

Leaderboard data: CC BY 4.0.
