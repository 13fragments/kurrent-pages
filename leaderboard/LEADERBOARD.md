# Leaderboard: Kurrent Pages Benchmark v1.0

Held-out set of 53 scored pages, ground truth v1.0, scored with harness v1.0.9 (every row rescored from its stored outputs on 2026-12-03 and 2026-12-04; each engine ran with the harness tag of the release that added it). Aggregates only: no page scores and no outputs are published. `cer_norm` is the normalized character error rate (protocol §4, §5); lower is better. Entity recall is the share of gold persons, places, and dates found in the output (§5.5). Seg-fail is the share of pages with `cer_norm` above 0.75 or an empty output (§5.4). Licence: CC BY 4.0.

## Overall and hard strata

| Engine | Category | n | `cer_norm` median | `cer_norm` mean | Entity recall median | Seg-fail | Hard strata (33) `cer_norm` median | Hard strata entity recall median | Fabrication proxy, pages > 0.10 (unadjudicated) |
|---|---|---|---|---|---|---|---|---|---|
| LightOnOCR-HGH (b-straub/LightOnOCR-3-1B-Historic-German-Handwriting, revision 47931fbe), with the image step of Kurrent Transcriber 1B | open VLM, fine-tuned on Kurrent; run by the maintainer at the author's request | 53 | **0.075** | 0.135 | 0.833 | 0% | 0.085 | 0.750 | 2 |
| LightOnOCR-HGH (b-straub/LightOnOCR-3-1B-Historic-German-Handwriting, revision 47931fbe), uncropped scans, maintainer settings | open VLM, fine-tuned on Kurrent | 53 | **0.090** | 0.134 | 0.833 | 0% | 0.098 | 0.750 | 2 |
| Transkribus German Genius (Super Model, model ID 265149) | commercial reference, run 2026-09-24 | 53 | **0.131** | 0.186 | 0.857 | 2% | 0.128 | 0.854 | 2 |
| Transkribus Text Titan II (model ID 579509) | commercial reference, run 2026-09-24 | 53 | **0.169** | 0.214 | 0.857 | 2% | 0.150 | 0.804 | 1 |
| CHURRO 3B (stanford-oval/churro-3B) | open VLM, zero-shot | 53 | **0.258** | 0.412 | 0.611 | 4% | 0.266 | 0.538 | 4 |
| Gemma 4 31B (google/gemma-4-31B-it, revision 842da379), benchmark zero-shot settings | open VLM, zero-shot; run by the maintainer | 53 | **0.290** | 0.271 | 0.667 | 0% | 0.328 | 0.658 | 1 |
| Kraken 7.0, kraken-german-xix-v1 model (dh-unibe/kraken-german-xix-v1, revision 945658d6) | open CRNN pipeline; run by the maintainer | 53 | **0.292** | 0.294 | 0.400 | 2% | 0.309 | 0.282 | 2 |
| Qwen3.5-27B (Qwen/Qwen3.5-27B, revision 81a287ca), benchmark zero-shot settings | open VLM, zero-shot; run by the maintainer | 53 | **0.346** | 0.369 | 0.650 | 6% | 0.403 | 0.500 | 2 |
| LightOnOCR-3-1B (lightonai/LightOnOCR-3-1B, revision 23d54408), model card settings | open VLM, zero-shot; run by the maintainer | 53 | **0.359** | 0.380 | 0.500 | 6% | 0.363 | 0.333 | 5 |
| LightOnOCR-3-4B (lightonai/LightOnOCR-3-4B, revision b71010f0), model card settings | open VLM, zero-shot; run by the maintainer | 53 | **0.375** | 0.355 | 0.562 | 4% | 0.397 | 0.567 | 0 |
| olmOCR-2-7B-1025 (BF16) | open VLM, zero-shot | 53 | **0.440** | 0.385 | 0.533 | 2% | 0.440 | 0.485 | 0 |
| Qwen3.5-4B | open VLM, zero-shot | 53 | **0.461** | 0.428 | 0.400 | 11% | 0.461 | 0.342 | 0 |
| Qwen3.5-4B, script-hint prompt | open VLM, zero-shot | 53 | **0.465** | 0.612 | 0.471 | 9% | 0.467 | 0.450 | 3 |
| GLM-OCR (zai-org/GLM-OCR, revision 2e85a628), GLM-OCR SDK 0.1.5 defaults | open OCR model, zero-shot; run by the maintainer | 53 | **0.538** | 0.505 | 0.250 | 11% | 0.538 | 0.218 | 0 |
| Qwen3-VL-4B-Instruct, script-hint prompt | open VLM, zero-shot | 53 | **0.540** | 0.587 | 0.250 | 13% | 0.572 | 0.250 | 2 |
| Qwen3-VL-4B-Instruct | open VLM, zero-shot | 53 | **0.581** | 0.601 | 0.250 | 13% | 0.585 | 0.232 | 3 |
| Kraken 7.0, rec_bohemica model (Zenodo 11673242) | open CRNN pipeline | 53 | **0.714** | 0.671 | 0.000 | 30% | 0.696 | 0.000 | 1 |
| dots.ocr (dots-studio/dots.ocr, revision c0111ce6), authors' parser defaults | open OCR model, zero-shot; run by the maintainer | 53 | **0.748** | 76.245 | 0.400 | 49% | 0.664 | 0.310 | 11 |
| DeepSeek-OCR-2 (deepseek-ai/DeepSeek-OCR-2, revision aaa02f38), "Free OCR." prompt | open OCR model, zero-shot; run by the maintainer | 53 | **0.802** | 2.026 | 0.000 | 64% | 0.779 | 0.000 | 9 |
| Tesseract 5.5.2, deu_latf (tessdata_best) | open CRNN pipeline | 53 | **0.840** | 0.786 | 0.000 | 87% | 0.871 | 0.000 | 0 |
| DeepSeek-OCR (deepseek-ai/DeepSeek-OCR, revision 9f30c71f), model card settings, "Free OCR." prompt | open OCR model, zero-shot; run by the maintainer | 53 | **0.868** | 1.505 | 0.000 | 70% | 0.868 | 0.000 | 5 |
| Calamari 2.3.1, fraktur_historical | open CRNN pipeline | 53 | **0.907** | 0.836 | 0.000 | 89% | 0.914 | 0.000 | 0 |

## More metrics

For reading only; the rank order stays the median `cer_norm`. Every section is in one table:
rows marked ‡ are frontier references and rows marked † are self-reported.
See the note "More metrics (v1.0.9)" for the definitions.

| Engine | Kind | Parameters | `cer_norm` median (95 % CI) | `cer_norm` micro | Token recall | Token over-extraction | Loop-guard cuts | `cer_dipl` median |
|---|---|---|---|---|---|---|---|---|
| LightOnOCR-HGH (b-straub/LightOnOCR-3-1B-Historic-German-Handwriting, revision 47931fbe), with the image step of Kurrent Transcriber 1B | handwriting model | 1.01B | 0.075 (0.046–0.181) | 0.115 | 0.752 | 0.236 | 1 | 0.078 |
| LightOnOCR-HGH (b-straub/LightOnOCR-3-1B-Historic-German-Handwriting, revision 47931fbe), uncropped scans, maintainer settings | handwriting model | 1.01B | 0.090 (0.046–0.182) | 0.114 | 0.750 | 0.236 | 0 | 0.091 |
| Transkribus German Genius (Super Model, model ID 265149) | handwriting model | — | 0.131 (0.089–0.199) | 0.228 | 0.748 | 0.226 | 0 | 0.132 |
| Transkribus Text Titan II (model ID 579509) | handwriting model | — | 0.169 (0.087–0.222) | 0.253 | 0.711 | 0.261 | 0 | 0.171 |
| CHURRO 3B (stanford-oval/churro-3B) | document OCR model | 3.75B | 0.258 (0.190–0.377) | 0.402 | 0.636 | 0.423 | 7 | 0.265 |
| Gemma 4 31B (google/gemma-4-31B-it, revision 842da379), benchmark zero-shot settings | general VLM | 31.27B | 0.290 (0.170–0.363) | 0.229 | 0.626 | 0.383 | 0 | 0.294 |
| Kraken 7.0, kraken-german-xix-v1 model (dh-unibe/kraken-german-xix-v1, revision 945658d6) | handwriting model | 4.1M | 0.292 (0.160–0.379) | 0.242 | 0.487 | 0.489 | 0 | 0.296 |
| Qwen3.5-27B (Qwen/Qwen3.5-27B, revision 81a287ca), benchmark zero-shot settings | general VLM | 27.78B | 0.346 (0.242–0.461) | 0.305 | 0.575 | 0.428 | 2 | 0.350 |
| LightOnOCR-3-1B (lightonai/LightOnOCR-3-1B, revision 23d54408), model card settings | document OCR model | 1.01B | 0.359 (0.247–0.518) | 0.321 | 0.535 | 0.444 | 5 | 0.380 |
| LightOnOCR-3-4B (lightonai/LightOnOCR-3-4B, revision b71010f0), model card settings | document OCR model | 4.54B | 0.375 (0.228–0.459) | 0.299 | 0.552 | 0.398 | 5 | 0.397 |
| olmOCR-2-7B-1025 (BF16) | document OCR model | 8.29B | 0.440 (0.291–0.510) | 0.325 | 0.510 | 0.453 | 1 | 0.462 |
| Qwen3.5-4B | general VLM | 4.66B | 0.461 (0.343–0.529) | 0.364 | 0.477 | 0.482 | 7 | 0.459 |
| Qwen3.5-4B, script-hint prompt | general VLM | 4.66B | 0.465 (0.345–0.543) | 0.458 | 0.479 | 0.546 | 4 | 0.476 |
| GLM-OCR (zai-org/GLM-OCR, revision 2e85a628), GLM-OCR SDK 0.1.5 defaults | document OCR model | 1.33B | 0.538 (0.408–0.643) | 0.438 | 0.343 | 0.610 | 0 | 0.534 |
| Qwen3-VL-4B-Instruct, script-hint prompt | general VLM | 4.44B | 0.540 (0.441–0.623) | 0.507 | 0.401 | 0.599 | 9 | 0.548 |
| Qwen3-VL-4B-Instruct | general VLM | 4.44B | 0.581 (0.457–0.633) | 0.518 | 0.396 | 0.583 | 13 | 0.584 |
| Kraken 7.0, rec_bohemica model (Zenodo 11673242) | handwriting model | 4.0M | 0.714 (0.581–0.749) | 0.609 | 0.098 | 0.907 | 0 | 0.726 |
| dots.ocr (dots-studio/dots.ocr, revision c0111ce6), authors' parser defaults | document OCR model | 3.04B | 0.748 (0.460–0.873) | 64.645 | 0.377 | 0.494 | 9 | 0.753 |
| DeepSeek-OCR-2 (deepseek-ai/DeepSeek-OCR-2, revision aaa02f38), "Free OCR." prompt | document OCR model | 3.39B | 0.802 (0.749–0.853) | 1.994 | 0.209 | 0.912 | 13 | 0.823 |
| Tesseract 5.5.2, deu_latf (tessdata_best) | print OCR engine | — | 0.840 (0.816–0.891) | 0.670 | 0.221 | 0.716 | 0 | 0.861 |
| DeepSeek-OCR (deepseek-ai/DeepSeek-OCR, revision 9f30c71f), model card settings, "Free OCR." prompt | document OCR model | 3.34B | 0.868 (0.778–0.911) | 1.422 | 0.266 | 0.832 | 24 | 0.871 |
| Calamari 2.3.1, fraktur_historical | print OCR engine | 7.7M | 0.907 (0.822–0.938) | 0.763 | 0.072 | 0.839 | 0 | 0.919 |
| Claude Fable 5.1 (claude-fable-5-1, effort max, Claude Code CLI) ‡ | general VLM | — | 0.055 (0.023–0.135) | 0.098 | 0.825 | 0.193 | 0 | 0.056 |
| GPT-6-Astra (gpt-6-astra, reasoning effort max, Codex CLI) ‡ | general VLM | — | 0.070 (0.023–0.145) | 0.109 | 0.819 | 0.188 | 0 | 0.071 |
| Kurrent Transcriber 1B (13fragments/kurrent-transcriber-1b, v1) † | handwriting model | 1.01B | 0.071 (0.037–0.150) | 0.097 | 0.767 | 0.214 | 0 | 0.076 |

## `cer_norm` median per stratum

Pages per stratum in brackets.

| Engine | suetterlin (13) | ugly_kurrent (12) | tidy_kurrent (2, indicative) | twentieth_century_kurrent (6) | nineteenth_c_civilian (5) | degraded_fraktur (5) | mixed_print_handwriting (3, indicative) | table_registry (3, indicative) | marginalia (2, indicative) | latin_cursive_1940s (2, indicative) |
|---|---|---|---|---|---|---|---|---|---|---|
| LightOnOCR-HGH (b-straub/LightOnOCR-3-1B-Historic-German-Handwriting, revision 47931fbe), with the image step of Kurrent Transcriber 1B | 0.045 | 0.203 | 0.067 | 0.214 | 0.068 | 0.013 | 0.274 | 0.075 | 0.210 | 0.135 |
| LightOnOCR-HGH (b-straub/LightOnOCR-3-1B-Historic-German-Handwriting, revision 47931fbe), uncropped scans, maintainer settings | 0.045 | 0.212 | 0.086 | 0.205 | 0.080 | 0.013 | 0.265 | 0.098 | 0.211 | 0.135 |
| Transkribus German Genius (Super Model, model ID 265149) | 0.080 | 0.168 | 0.087 | 0.275 | 0.133 | 0.013 | 0.247 | 0.128 | 0.174 | 0.079 |
| Transkribus Text Titan II (model ID 579509) | 0.077 | 0.211 | 0.145 | 0.199 | 0.147 | 0.016 | 0.372 | 0.150 | 0.269 | 0.184 |
| CHURRO 3B (stanford-oval/churro-3B) | 0.232 | 0.387 | 2.902 | 0.452 | 0.303 | 0.004 | 0.419 | 0.182 | 0.238 | 0.216 |
| Gemma 4 31B (google/gemma-4-31B-it, revision 842da379), benchmark zero-shot settings | 0.174 | 0.371 | 0.338 | 0.284 | 0.298 | 0.007 | 0.396 | 0.268 | 0.434 | 0.122 |
| Kraken 7.0, kraken-german-xix-v1 model (dh-unibe/kraken-german-xix-v1, revision 945658d6) | 0.198 | 0.338 | 0.113 | 0.362 | 0.169 | 0.065 | 0.449 | 0.188 | 0.454 | 0.387 |
| Qwen3.5-27B (Qwen/Qwen3.5-27B, revision 81a287ca), benchmark zero-shot settings | 0.230 | 0.461 | 0.566 | 0.359 | 0.461 | 0.006 | 0.470 | 0.275 | 0.512 | 0.124 |
| LightOnOCR-3-1B (lightonai/LightOnOCR-3-1B, revision 23d54408), model card settings | 0.286 | 0.523 | 0.428 | 0.486 | 0.402 | 0.008 | 0.563 | 0.247 | 0.601 | 0.199 |
| LightOnOCR-3-4B (lightonai/LightOnOCR-3-4B, revision b71010f0), model card settings | 0.225 | 0.451 | 0.471 | 0.419 | 0.411 | 0.011 | 0.611 | 0.222 | 0.537 | 0.137 |
| olmOCR-2-7B-1025 (BF16) | 0.291 | 0.507 | 0.653 | 0.516 | 0.509 | 0.007 | 0.482 | 0.254 | 0.541 | 0.124 |
| Qwen3.5-4B | 0.392 | 0.521 | 0.585 | 0.531 | 0.526 | 0.009 | 0.628 | 0.304 | 0.550 | 0.151 |
| Qwen3.5-4B, script-hint prompt | 0.388 | 0.545 | 0.561 | 0.563 | 0.535 | 0.009 | 0.516 | 0.299 | 0.560 | 0.151 |
| GLM-OCR (zai-org/GLM-OCR, revision 2e85a628), GLM-OCR SDK 0.1.5 defaults | 0.499 | 0.534 | 0.798 | 0.595 | 0.637 | 0.030 | 0.643 | 0.408 | 0.709 | 0.278 |
| Qwen3-VL-4B-Instruct, script-hint prompt | 0.512 | 0.604 | 0.670 | 0.593 | 0.614 | 0.021 | 0.627 | 0.441 | 0.735 | 0.278 |
| Qwen3-VL-4B-Instruct | 0.472 | 0.631 | 0.775 | 0.603 | 0.706 | 0.021 | 0.627 | 0.458 | 0.738 | 0.253 |
| Kraken 7.0, rec_bohemica model (Zenodo 11673242) | 0.758 | 0.681 | 0.514 | 0.742 | 0.771 | 0.347 | 0.737 | 0.581 | 0.742 | 0.734 |
| dots.ocr (dots-studio/dots.ocr, revision c0111ce6), authors' parser defaults | 0.654 | 0.815 | 1.190 | 0.652 | 0.758 | 0.010 | 284.631 | 0.460 | 0.778 | 119.243 |
| DeepSeek-OCR-2 (deepseek-ai/DeepSeek-OCR-2, revision aaa02f38), "Free OCR." prompt | 0.761 | 0.784 | 4.206 | 0.890 | 0.962 | 0.225 | 2.071 | 0.555 | 6.603 | 5.534 |
| Tesseract 5.5.2, deu_latf (tessdata_best) | 1.000 | 0.862 | 0.847 | 0.839 | 0.825 | 0.034 | 0.864 | 0.776 | 0.810 | 0.754 |
| DeepSeek-OCR (deepseek-ai/DeepSeek-OCR, revision 9f30c71f), model card settings, "Free OCR." prompt | 0.836 | 0.868 | 0.843 | 1.097 | 0.926 | 0.030 | 0.842 | 0.546 | 0.935 | 7.369 |
| Calamari 2.3.1, fraktur_historical | 0.886 | 0.913 | 0.911 | 0.938 | 0.919 | 0.360 | 0.942 | 0.914 | 0.853 | 0.744 |

## Entity recall median per stratum

Pages per stratum in brackets.

| Engine | suetterlin (13) | ugly_kurrent (12) | tidy_kurrent (2, indicative) | twentieth_century_kurrent (6) | nineteenth_c_civilian (5) | degraded_fraktur (5) | mixed_print_handwriting (3, indicative) | table_registry (3, indicative) | marginalia (2, indicative) | latin_cursive_1940s (2, indicative) |
|---|---|---|---|---|---|---|---|---|---|---|
| LightOnOCR-HGH (b-straub/LightOnOCR-3-1B-Historic-German-Handwriting, revision 47931fbe), with the image step of Kurrent Transcriber 1B | 0.929 | 0.425 | 1.000 | 0.917 | 0.938 | 0.869 | 0.444 | 0.857 | 0.143 | 0.694 |
| LightOnOCR-HGH (b-straub/LightOnOCR-3-1B-Historic-German-Handwriting, revision 47931fbe), uncropped scans, maintainer settings | 0.929 | 0.361 | 1.000 | 0.917 | 0.733 | 0.869 | 0.571 | 0.857 | 0.143 | 0.694 |
| Transkribus German Genius (Super Model, model ID 265149) | 1.000 | 0.814 | 1.000 | 0.633 | 0.938 | 0.917 | 0.571 | 0.857 | 0.714 | 0.736 |
| Transkribus Text Titan II (model ID 579509) | 1.000 | 0.376 | 1.000 | 0.550 | 0.938 | 0.929 | 0.429 | 0.750 | 0.143 | 0.556 |
| CHURRO 3B (stanford-oval/churro-3B) | 0.667 | 0.122 | 0.750 | 0.450 | 0.067 | 1.000 | 0.400 | 0.688 | 0.429 | 0.514 |
| Gemma 4 31B (google/gemma-4-31B-it, revision 842da379), benchmark zero-shot settings | 0.750 | 0.038 | 1.000 | 0.400 | 0.812 | 0.964 | 0.429 | 0.688 | 0.143 | 0.444 |
| Kraken 7.0, kraken-german-xix-v1 model (dh-unibe/kraken-german-xix-v1, revision 945658d6) | 0.333 | 0.143 | 0.750 | 0.400 | 0.500 | 0.653 | 0.143 | 0.429 | 0.000 | 0.111 |
| Qwen3.5-27B (Qwen/Qwen3.5-27B, revision 81a287ca), benchmark zero-shot settings | 0.750 | 0.077 | 1.000 | 0.300 | 0.688 | 1.000 | 0.400 | 0.812 | 0.000 | 0.528 |
| LightOnOCR-3-1B (lightonai/LightOnOCR-3-1B, revision 23d54408), model card settings | 0.500 | 0.000 | 1.000 | 0.333 | 0.667 | 0.792 | 0.286 | 0.750 | 0.000 | 0.444 |
| LightOnOCR-3-4B (lightonai/LightOnOCR-3-4B, revision b71010f0), model card settings | 0.667 | 0.000 | 0.500 | 0.367 | 0.688 | 0.853 | 0.222 | 0.667 | 0.000 | 0.403 |
| olmOCR-2-7B-1025 (BF16) | 0.643 | 0.077 | 0.500 | 0.375 | 0.533 | 0.980 | 0.400 | 0.562 | 0.000 | 0.542 |
| Qwen3.5-4B | 0.529 | 0.000 | 0.250 | 0.450 | 0.000 | 0.857 | 0.000 | 0.667 | 0.000 | 0.514 |
| Qwen3.5-4B, script-hint prompt | 0.667 | 0.000 | 0.250 | 0.333 | 0.000 | 0.815 | 0.111 | 0.667 | 0.143 | 0.444 |
| GLM-OCR (zai-org/GLM-OCR, revision 2e85a628), GLM-OCR SDK 0.1.5 defaults | 0.214 | 0.000 | 0.500 | 0.000 | 0.500 | 0.690 | 0.222 | 0.375 | 0.000 | 0.444 |
| Qwen3-VL-4B-Instruct, script-hint prompt | 0.250 | 0.000 | 0.500 | 0.000 | 0.467 | 0.768 | 0.286 | 0.562 | 0.000 | 0.347 |
| Qwen3-VL-4B-Instruct | 0.250 | 0.000 | 0.500 | 0.000 | 0.000 | 0.768 | 0.200 | 0.571 | 0.000 | 0.458 |
| Kraken 7.0, rec_bohemica model (Zenodo 11673242) | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.069 |
| dots.ocr (dots-studio/dots.ocr, revision c0111ce6), authors' parser defaults | 0.333 | 0.000 | 0.500 | 0.333 | 0.600 | 1.000 | 0.286 | 0.500 | 0.000 | 0.403 |
| DeepSeek-OCR-2 (deepseek-ai/DeepSeek-OCR-2, revision aaa02f38), "Free OCR." prompt | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.208 | 0.000 | 0.286 | 0.000 | 0.000 |
| Tesseract 5.5.2, deu_latf (tessdata_best) | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.857 | 0.000 | 0.000 | 0.000 | 0.042 |
| DeepSeek-OCR (deepseek-ai/DeepSeek-OCR, revision 9f30c71f), model card settings, "Free OCR." prompt | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.768 | 0.000 | 0.125 | 0.000 | 0.000 |
| Calamari 2.3.1, fraktur_historical | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.208 | 0.000 | 0.000 | 0.000 | 0.000 |

## Frontier reference

General-purpose frontier models, each a single run on one date through the vendor's command-line tool with the benchmark prompt and the page image only (no tools). Only page images were sent; model training on the data was off in both accounts. Vendor models change, so these rows are snapshots. They are not ranked with the main table.

| Engine | Category | n | `cer_norm` median | `cer_norm` mean | Entity recall median | Seg-fail | Hard strata (33) `cer_norm` median | Hard strata entity recall median | Fabrication proxy, pages > 0.10 (unadjudicated) |
|---|---|---|---|---|---|---|---|---|---|
| Claude Fable 5.1 (claude-fable-5-1, effort max, Claude Code CLI) | frontier VLM reference, run 2026-10-31 | 53 | **0.055** | 0.113 | 1.000 | 0% | 0.058 | 0.951 | 0 |
| GPT-6-Astra (gpt-6-astra, reasoning effort max, Codex CLI) | frontier VLM reference, run 2026-11-06 | 53 | **0.070** | 0.128 | 0.933 | 0% | 0.106 | 0.870 | 0 |

`cer_norm` median per stratum:

| Engine | suetterlin (13) | ugly_kurrent (12) | tidy_kurrent (2, indicative) | twentieth_century_kurrent (6) | nineteenth_c_civilian (5) | degraded_fraktur (5) | mixed_print_handwriting (3, indicative) | table_registry (3, indicative) | marginalia (2, indicative) | latin_cursive_1940s (2, indicative) |
|---|---|---|---|---|---|---|---|---|---|---|
| Claude Fable 5.1 (claude-fable-5-1, effort max, Claude Code CLI) | 0.011 | 0.139 | 0.081 | 0.132 | 0.088 | 0.003 | 0.228 | 0.083 | 0.180 | 0.027 |
| GPT-6-Astra (gpt-6-astra, reasoning effort max, Codex CLI) | 0.019 | 0.160 | 0.088 | 0.105 | 0.078 | 0.003 | 0.320 | 0.106 | 0.237 | 0.028 |

## Self-reported (benchmark maintainer)

13fragments maintains this benchmark and also built the models in this section. 13fragments scored them with the same scorer and protocol as every other row. Because of this conflict of interest, these rows are self-reported and are not ranked with the main table.

| Engine | Category | n | `cer_norm` median | `cer_norm` mean | Entity recall median | Seg-fail | Hard strata (33) `cer_norm` median | Hard strata entity recall median | Fabrication proxy, pages > 0.10 (unadjudicated) |
|---|---|---|---|---|---|---|---|---|---|
| Kurrent Transcriber 1B (13fragments/kurrent-transcriber-1b, v1) | open VLM, fine-tuned on Kurrent; published by the benchmark maintainer | 53 | **0.071** | 0.113 | 0.833 | 0% | 0.091 | 0.775 | 2 |

`cer_norm` median per stratum:

| Engine | suetterlin (13) | ugly_kurrent (12) | tidy_kurrent (2, indicative) | twentieth_century_kurrent (6) | nineteenth_c_civilian (5) | degraded_fraktur (5) | mixed_print_handwriting (3, indicative) | table_registry (3, indicative) | marginalia (2, indicative) | latin_cursive_1940s (2, indicative) |
|---|---|---|---|---|---|---|---|---|---|---|
| Kurrent Transcriber 1B (13fragments/kurrent-transcriber-1b, v1) | 0.027 | 0.168 | 0.071 | 0.171 | 0.071 | 0.006 | 0.210 | 0.128 | 0.185 | 0.064 |

## Notes

- **Hard strata** are the §8 set of 33 pages: ugly_kurrent, suetterlin, table_registry,
  marginalia, and mixed_print_handwriting.
- **Small strata.** A stratum with fewer than 5 pages is indicative only. Read every
  median with its page count.
- **Fabrication.** The proxy column counts pages whose automatic long-insertion rate
  (v0.1) is above 0.10. It is a review diagnostic, not a fabrication verdict. T3, the
  adjudicated check for invented text (two AI model reviewers, §10, 2026-11-06), ran only
  for Kurrent Transcriber 1B and LightOnOCR-HGH in their run of 2026-11-17: each had 0 of
  53 pages with invented text, which meets the T3 pass rule of §10 (2026-11-06). No other
  row has a T3 result; the image-step row of LightOnOCR-HGH has none either. In
  `leaderboard.json`, `t3_status` is "unresolved" for every row:
  that harness field does not apply the §10 rule.
- **Reproducibility.** VLM rows are single runs in one serving state, with greedy decoding
  except the LightOnOCR-3 rows (one sample at temperature 0.2 with a fixed seed). On the
  maintainer's hardware, a serving-state change moved medians by about 0.02. Rows from
  one run compare exactly; rows from different runs carry that noise.
- **Repeat runs (v1.0.7).** Four rows ran three more times on 2026-11-26 (§10). The three
  LightOnOCR rows gave the same median in all four runs. CHURRO 3B gave 0.236 to 0.263,
  with 13 of 53 replies at the token limit in each repeat. Every pairwise order held, and no
  published score changed. Read a row within about 0.03 of CHURRO 3B as not ordered against it.
- **Image position.** The author of LightOnOCR-HGH observed that a shift of the image by
  half a patch (7 pixels) can change what models of this kind read, for example whether a
  faint first line is read. The maintainer has not measured this on the benchmark pages.
  Read small differences between closely related models with care.
- **Loop guard.** VLM outputs that stopped at the token limit are scored without their
  trailing repetition loop (§10, 2026-10-16). Kurrent Transcriber 1B also removes repeated
  runs (`run_removal_v1`, §10, 2026-11-13). `loop_policy_pages` in `leaderboard.json`
  counts the pages that this step changed.
- **Fine-tuned rows (added in v1.0.4).** Kurrent Transcriber 1B and LightOnOCR-HGH ran in
  one sealed run on 2026-11-17 (§10). Both used greedy decoding, at most 4,096 tokens, the
  page image only, a windowed repetition penalty of 1.1 over 20 tokens (the vLLM plugin
  ships with the Kurrent Transcriber 1B repository), and the LightOnOCR output map
  (`lighton-marks`). Kurrent Transcriber 1B also used its image step (`furniture_fp_v16`)
  and run removal, as its model card documents. For LightOnOCR-HGH, these are the
  maintainer's settings. The maintainer of this benchmark publishes Kurrent Transcriber 1B.
- **LightOnOCR-HGH, two rows (second row added in v1.0.6).** The first LightOnOCR-HGH row
  read the unchanged scans. At the model author's request, the second used the image step
  of Kurrent Transcriber 1B (`furniture_fp_v16`) on 2026-11-19 (§10). This step paints scan
  furniture outside the leaf and keeps the image size. It does not crop to the paper edge
  or split a double-page spread. Neither row has the input preparation of the model card.
- **LightOnOCR-HGH, result.** Median 0.075 with the image step, 0.090 without. Under the
  rule registered before the run, the two are level within the serving drift, so the result
  does not show that the image step helps. Kurrent Transcriber 1B ran in the same session
  as a drift control and scored 0.071, as recorded; the difference of 0.004 is also level.
  The image-step row had one loop-guard cut.
- **Maintainer runs (added in v1.0.5).** The maintainer ran LightOnOCR-3-1B,
  LightOnOCR-3-4B, and kraken-german-xix-v1 on 2026-11-19 (§10), each once, at a pinned
  revision with the settings of its model card. LightOnOCR-3: page image only, temperature
  0.2, top_p 0.9, a fixed seed, at most 4,096 tokens, and no output map; the 4B row also
  uses the card client's thumbnail step (at most 2,048 pixels per side). The two
  LightOnOCR-3 rows differ by less than the serving drift; read them as level.
  kraken-german-xix-v1: the card's command, kraken 7.0 baseline segmentation and
  recognition. Model owners can ask for a run with other settings (`SUBMITTING.md`).
- **Maintainer runs, batch 3 (added in v1.0.7).** The maintainer ran six open models on
  2026-11-25 and 2026-11-26 (§10), each once, at a pinned revision. Gemma 4 31B and
  Qwen3.5-27B: the zero-shot settings of the Qwen3.5-4B row (greedy, repetition penalty 1.1,
  at most 4,096 tokens, thinking off; both vendors recommend sampling). Gemma 4 used an
  image budget of 1,120 vision tokens. GLM-OCR: its SDK 0.1.5 with defaults, without
  speculative decoding.
- **Batch 3, document-OCR models.** dots.ocr: the authors' parser with its defaults
  (temperature 0.1, no seed, at most 16,384 tokens). Its picture regions come out as base64
  image data, which counts against the engine and explains its mean. DeepSeek-OCR and
  DeepSeek-OCR-2: the card prompt "Free OCR."; on many pages both repeat one short sequence
  until the token limit.
- **Batch 3, not run.** Unlimited-OCR (setup failed after two server starts), Chandra OCR 2 (its
  licence excludes users with a competing product), and Unlimited-OCR-2 (needs its own
  serving build). The drift control, LightOnOCR-HGH with the image step, reproduced its
  median of 0.075 in every session where it ran.
- **Harness.** The rows added in v1.0.4 were scored with harness v1.0.4. It adds opt-in
  engine keys: an image step, run removal, and an output map (§10, 2026-11-13 and
  2026-11-15). The rows added in v1.0.5 were scored with harness v1.0.5. It adds opt-in
  sampling keys, an image step, and a line-model engine type (§10, 2026-11-19). The row
  added in v1.0.6 was scored with the same harness.
- **Harness v1.0.7.** The rows added in v1.0.7 were scored with harness v1.0.7. It adds an
  engine type for the authors' page pipelines, a key that sends the prompt before the image,
  and an output map (§10, 2026-11-25).
- **Illegible marks.** `cer_norm` scores `[unleserlich]` as ordinary text. Where the ground
  truth has text, the mark costs its 13 characters. So an engine that marks a spot instead
  of guessing pays this cost. LightOnOCR-HGH writes ▨, which its output map turns into
  `[unleserlich]`. A later protocol version may score the mark differently.
- **Entity match (v1.0.8).** Harness v1.0.8 changes only the entity match (§10, 2026-11-28
  and 2026-12-01). Common punctuation, quote marks, and hyphens at the edge of a name no
  longer count as a misread letter. A date without a year or without a day can match.
- **Entity rescore (v1.0.8).** Every row was scored again from its stored outputs; no engine
  ran again. Every OCR metric is unchanged. Entity recall changed for German Genius (0.850 to
  0.857), CHURRO 3B (0.588 to 0.611), Claude Fable 5.1 (0.944 to 1.000), and in some strata.
  Entity recall from v1.0.8 does not compare with earlier releases.
- **More metrics (v1.0.9).** Harness v1.0.9 adds aggregates for reading only (§10,
  2026-12-03). Every row was scored again from its stored outputs, and every published
  number is unchanged.
  - *95 % CI*: the 2.5th and 97.5th percentiles of the median `cer_norm` over 10,000
    resamples of the 20 source volumes. Where two intervals overlap, the order of the two
    rows is not settled.
  - *`cer_norm` micro*: character errors summed over all 53 pages and divided by the summed
    reference length. Long pages count more, and one runaway output can lift it above 1.
  - *Token recall*: the share of reference words that the output also holds, in any order.
  - *Token over-extraction*: the share of output words that the reference does not hold.
  - *Loop-guard cuts*: pages whose output stopped at the token limit in a repetition loop
    and was cut (see Loop guard).
  - *Kind* and *Parameters*: labels from the maintainer, not scores. The parameter count is
    the weight count of the pinned revision, from its safetensors files or the CRNN
    checkpoint. Closed services and Tesseract have none.
- **Entity recall is a median over pages.** A value of 1.000 means that the engine found
  every gold person, place, and date on more than half of the pages with at least one gold
  label. Claude Fable 5.1 found every label on 23 of those 45 pages, and 294 of 373 labels.
- **Self-reported row.** Kurrent Transcriber 1B is in its own section, outside the
  rank order, because the maintainer of this benchmark built it (§10, 2026-11-25). The move
  did not change its scores. From v1.0.7, a maintainer model runs on the held-out pages at most
  once per public release, after it is chosen on development sets (§10, 2026-11-26).
- **Annex pages** are reported only and are not a fabrication signal (§10, 2026-10-18).
- **Commercial references.** Transkribus rows ran on 2026-09-24 through the Transkribus
  service.
- **Frontier reference.** Claude Fable 5.1 and GPT-6-Astra ran at their highest
  effort setting through the Claude Code CLI and the Codex CLI on the maintainer's
  subscriptions. The rows record the run date; a later model version can score
  differently.
- **Submissions:** see [`SUBMITTING.md`](../SUBMITTING.md). One scored submission per
  engine per 30 days.
