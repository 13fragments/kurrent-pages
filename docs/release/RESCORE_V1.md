---
read_when: You cite a leaderboard number, change the scoring code, or move the release tag.
---

# Release rescore at `v1.0.0-rc1` (blocker B6)

**Result: no published median changed.** Every leaderboard run was rescored from
its stored outputs with the harness at local tag `v1.0.0-rc1` (`cb479c3`). 116
published aggregates of the 18 runs listed below were compared; none differs by more than 0.001 (seg-fail
rates: more than their whole-percent rounding). Every overall, hard-strata, and
per-stratum aggregate of the stored score files (harness `9a04af7` rescored at
`da5ec8c`) is reproduced exactly. One more stored run, an external reference
reading that is not on the leaderboard, was rescored the same way with no
difference; it is not listed.

## Method

1. Each stored run under `evals/own_gold/runs/` was copied per engine (outputs and
   `run.json`, with `engines` reduced to that engine) to
   `evals/release_v1/rescore_rc1/`. The stored runs and scores did not change.
   No engine ran again.
2. Each copy was scored from a clean worktree of `v1.0.0-rc1` with
   `harness report --aggregates-only` against GT v1.0 and the frozen entity lists.
   All 19 exited 0 with no missing, unbound, or unannotated page.
3. The public outputs (19 `report_public.md` and 19 `aggregates.json`) contain no
   page ID: the built-in check passed for each, and an independent grep for
   `G01`–`G52b`, `A01`, and `A02` over all 38 files found none.
4. Published values: the Gate 0 table and the 2026-10-18 CHURRO rescore in
   `docs/GT_V1.md` of the private evaluation repository; model-track D-2026-10-18-04 and
   D-2026-10-21-01 (with its 2026-10-25 evidence), and EXP-20261023-9b-2mp.
   Published values have three decimals, so a difference up to 0.0005 is
   rounding.

## Comparison

"Other published aggregates" are the mean, entity recall, seg-fail rate, the §8
hard-strata values, and the per-stratum medians where a record publishes them.

| Run | Engine | Published median | Rescore median | Difference | Other published aggregates compared | Largest other difference |
|---|---|---|---|---|---|---|
| `20260924-112302_sealed` | `calamari_fraktur` | 0.907 | 0.9066 | -0.0004 | 6 (incl. 2 seg-fail %) | 0.0002 |
| `20260924-112302_sealed` | `churro` | 0.258 | 0.2583 | +0.0003 | 6 (incl. 2 seg-fail %) | 0.0005 |
| `20260924-112302_sealed` | `kraken_kurrent` | 0.714 | 0.7141 | +0.0001 | 6 (incl. 2 seg-fail %) | 0.0005 |
| `20260924-112302_sealed` | `olmocr2_7b` | 0.440 | 0.4399 | -0.0001 | 6 (incl. 2 seg-fail %) | 0.0003 |
| `20260924-112302_sealed` | `qwen35_4b` | 0.461 | 0.4608 | -0.0002 | 6 (incl. 2 seg-fail %) | 0.0003 |
| `20260924-112302_sealed` | `qwen35_4b_hint` | 0.465 | 0.4646 | -0.0004 | 6 (incl. 2 seg-fail %) | 0.0004 |
| `20260924-112302_sealed` | `qwen3vl_4b` | 0.581 | 0.5811 | +0.0001 | 6 (incl. 2 seg-fail %) | 0.0002 |
| `20260924-112302_sealed` | `qwen3vl_4b_hint` | 0.540 | 0.5395 | -0.0005 | 6 (incl. 2 seg-fail %) | 0.0004 |
| `20260924-112302_sealed` | `tesseract_fraktur` | 0.840 | 0.8404 | +0.0004 | 6 (incl. 2 seg-fail %) | 0.0004 |
| `20260924-112302_sealed` | `transkribus_german_genius` | 0.131 | 0.1313 | +0.0003 | 6 (incl. 2 seg-fail %) | 0.0003 |
| `20260924-112302_sealed` | `transkribus_text_titan_ii` | 0.169 | 0.1690 | +0.0000 | 6 (incl. 2 seg-fail %) | 0.0004 |
| `20261018-154538_gate1_sealed` | `gate1_run2_s1000` | 0.283 | 0.2827 | -0.0003 | 4 | 0.0004 |
| `20261018-154538_gate1_sealed` | `gate1_run3_s1200` | 0.274 | 0.2740 | -0.0000 | 4 | 0.0004 |
| `20261018-154538_gate1_sealed` | `qwen35_4b` | 0.445 | 0.4450 | +0.0000 | 4 | 0.0007 |
| `20261020-164104_gate1_9b_sealed` | `gate1_run7_s800` | 0.189 | 0.1889 | -0.0001 | 6 | 0.0005 |
| `20261020-164104_gate1_9b_sealed` | `qwen35_9b` | 0.389 | 0.3886 | -0.0004 | 4 | 0.0004 |
| `20261025-065703_gate1_run11_sealed` | `gate1_run11_s800` | 0.158 | 0.1581 | +0.0001 | 6 | 0.0005 |
| `20261025-065703_gate1_run11_sealed` | `qwen35_9b` | 0.389 | 0.3886 | -0.0004 | 4 | 0.0004 |

## Differences above 0.001

None.

## Notes

- The two `qwen35_9b` rows (2026-10-20 and 2026-10-25 runs) are equal on every
  aggregate, as recorded on 2026-10-25.
- The Gate 0 `qwen35_4b` row (0.461) and the Gate 1 4B run's `qwen35_4b` row
  (0.445) are two serving states; the leaderboard uses the Gate 0 row.
- Loop-guard cuts are unchanged: CHURRO 7, Qwen3.5-4B 7, Qwen3-VL-4B 13, Run 11
  step 800 1.

## Frontier reference rows (v1.0.3)

Release v1.0.3 lists two frontier runs in a separate section, scored by the same method
(copy per engine to `evals/release_v1/rescore_rc1/`, `harness report --aggregates-only` from a
clean worktree of `v1.0.0-rc1`):

- Claude Fable 5.1, `20261031-155542_fable51_max_sealed`: the unlisted reference run above.
  Published median 0.055; rescore 0.0550; no difference.
- GPT-6-Astra, `20261106-210056_gpt6_astra_max_sealed` (§10, 2026-11-06): first scored by this
  method, so it has no earlier published value. Median 0.0702; no loop-guard cut, no failed page.

## Rows added in v1.0.4

Release v1.0.4 adds two rows from the sealed run `20261117-114437_merge_gold_sealed` (§10,
2026-11-17 and 2026-11-18). The outputs and adjudications of each engine were copied to
`evals/release_v1/rescore_rc1/`, with `run.json` reduced to that engine. Each copy was scored with
`harness report --aggregates-only` from a clean worktree of the v1.0.4 harness. The v1.0.0-rc1
harness cannot score these engines, because it does not know their engine keys.

- Kurrent Transcriber 1B, `merge_r2s1702_hgh`: median 0.0713; the model-track readout of the run
  reported 0.071. No failed page, no loop-guard cut; run removal changed 0 pages.
- LightOnOCR-HGH, `lighton_hgh`: median 0.0899; the readout reported 0.090. No failed page, no
  loop-guard cut.

Both rows were scored against the GT digest `88ccc5879c1b74c2…`. Each of its 53 files has the
sha256 recorded at the GT v1.0 freeze (2026-10-16). The entity lists match their 2026-10-18
freeze, and the page selection and image freeze match the v1.0 runs. So the new rows use GT v1.0.
The earlier rows were not rescored with the v1.0.4 harness. Their engines set none of the new
keys, so their OCR metrics and public aggregates use unchanged code.

## Rows added in v1.0.5

Release v1.0.5 adds three rows from batch 1 of the maintainer runs (§10, 2026-11-19). Two come from
the sealed run `20261119-073625_batch1_vlm_sealed`, one from the sealed run
`20261119-054405_batch1_lines_sealed`. The outputs of each engine were copied to
`evals/release_v1/rescore_rc1/`, with `run.json` reduced to that engine. Each copy was scored with
`harness score` and `harness report --aggregates-only` from a clean tree of the v1.0.5 harness
(`77c3f78`).

- LightOnOCR-3-1B, `lightonocr3_1b_card`: median 0.3589, the same as the score of the full run.
  No failed page; the loop guard cut 5 pages.
- LightOnOCR-3-4B, `lightonocr3_4b_card`: median 0.3747, the same as the score of the full run.
  No failed page; the loop guard cut 5 pages.
- kraken-german-xix-v1, `kraken_german_xix_v1`: median 0.2918. No failed page. This release is its
  first score.

The drift control of the VLM session, Kurrent Transcriber 1B (`merge_r2s1702_hgh`), reproduced its
published median of 0.0713. All three rows were scored against the GT digest `88ccc5879c1b74c2…`,
the same check as v1.0.4: each GT file has the sha256 recorded at the GT v1.0 freeze, the entity
lists match their 2026-10-18 freeze, and the page selection and image freeze of both runs match the
v1.0 runs. The earlier rows were not rescored. Their engines set none of the new keys, so their
requests, OCR metrics, and public aggregates use unchanged code.

## Row added in v1.0.6

Release v1.0.6 adds one row from the sealed run `20261119-121555_hgh_fp_v16_sealed` (§10,
2026-11-19): LightOnOCR-HGH with the image step of Kurrent Transcriber 1B. The outputs of each
engine of the run were copied to `evals/release_v1/rescore_rc1/`, with `run.json` reduced to that
engine. Each copy was scored with `harness score` and `harness report --aggregates-only` at
`a142ddf`, whose harness code equals that of v1.0.5.

- LightOnOCR-HGH with the image step, `lighton_hgh_fp_v16`: median 0.0751. No failed page; the
  loop guard cut 1 page.

The drift control of the run, Kurrent Transcriber 1B (`merge_r2s1702_hgh`), reproduced its
published median of 0.0713 and its published aggregates. The row was scored against the GT digest
`88ccc5879c1b74c2…`, the same check as v1.0.4 and v1.0.5: each GT file has the sha256 recorded at
the GT v1.0 freeze, the entity lists match their 2026-10-18 freeze, and the page selection and image
freeze of the run match the v1.0 runs. The earlier rows were not rescored.

## Rows added in v1.0.7

Release v1.0.7 adds six rows from batch 3 of the maintainer runs (§10, 2026-11-25), from four sealed
runs: `20261125-175130_batch3_b1_sealed` (DeepSeek-OCR, DeepSeek-OCR-2),
`20261125-202609_batch3_b2_sealed` (GLM-OCR, dots.ocr), `20261126-081705_batch3_a2_sealed` (Gemma 4
31B), and `20261126-100222_batch3_a3_sealed` (Qwen3.5-27B). The outputs of each engine were copied
to `evals/release_v1/rescore_rc1/`, with `run.json` reduced to that engine. Each copy was scored with
`harness score` and `harness report --aggregates-only` from a clean tree of the v1.0.7 harness
(`b40c573`).

- Gemma 4 31B, `gemma4_31b`: median 0.2902. No failed page; the loop guard cut no page.
- Qwen3.5-27B, `qwen35_27b`: median 0.3457. No failed page; the loop guard cut 2 pages.
- GLM-OCR, `glm_ocr_sdk`: median 0.5382. No failed page; the loop guard cut no page.
- dots.ocr, `dots_ocr_parser`: median 0.7479. No failed page; the loop guard cut 9 pages.
- DeepSeek-OCR-2, `deepseek_ocr2_free`: median 0.8024. No failed page; the loop guard cut 13 pages.
- DeepSeek-OCR, `deepseek_ocr_free`: median 0.8682. No failed page; the loop guard cut 24 pages.

Each median is the same as the score of the full run. The drift control,
LightOnOCR-HGH with the image step (`lighton_hgh_fp_v16`), ran in three of the four runs and
reproduced its published median of 0.0751 in each. Run B1 has no control; B2 ran the control on the
same GPU type in the same data center. All rows were scored against the GT digest
`88ccc5879c1b74c2…`, the same check as v1.0.4 to v1.0.6: each GT file has the sha256 recorded at the
GT v1.0 freeze, the entity lists match their 2026-10-18 freeze, and the page selection and image
freeze of the runs match the v1.0 runs.

The earlier rows were not rescored. Their engines set none of the new keys, so their requests, OCR
metrics, and public aggregates use unchanged code. As a check, the recorded runs of CHURRO 3B,
LightOnOCR-HGH (both rows), and LightOnOCR-3-1B were scored again with the v1.0.7 harness: each gave
its published median. Kurrent Transcriber 1B keeps its published aggregates in the self-reported
section.

## Release v1.0.8: every row rescored

Release v1.0.8 changes the entity match (§10, 2026-11-28 and 2026-12-01), so every row was scored
again. The stored outputs of each of the 25 rows (the same copies as above, with `run.json` reduced
to the engine) were copied to `evals/release_v1/rescore_v108/`. Each copy was scored with
`harness report --aggregates-only` from a clean worktree of `8164af9`, the harness of tag `v1.0.8`.
No engine ran again. A second scoring from a scratch copy of the same trees gave the same
aggregates.

- Every aggregate other than entity recall equals the v1.0.7 aggregate. This covers the error
  rates, reading-order cost, and seg-fail rate of every group, and the kill check, fabrication
  proxy, gap, and annex fields.
- The overall entity recall median changed for three rows: Transkribus German Genius 0.850 →
  0.857, CHURRO 3B 0.588 → 0.611, and Claude Fable 5.1 0.944 → 1.000. 16 of the 25 rows
  changed in at least one group.
- All rows were scored against the GT digest `88ccc5879c1b74c2…`.

The v1.0.7 aggregates stay in `evals/release_v1/public_rc1/`; the v1.0.8 aggregates are in
`evals/release_v1/public_v108/`.
