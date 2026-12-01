---
read_when: You publish or cite release v1.0.8 of the Kurrent Pages Benchmark.
---

# Kurrent Pages Benchmark v1.0.8 release notes

Scoring, leaderboard, and protocol release. The benchmark version stays v1.0: the ground truth, the
pages, the prompts, and the OCR metric definitions are those of v1.0.7, and no OCR score changed. OCR
scores compare directly across v1.0.0 to v1.0.8. Entity recall changed, so entity recall from v1.0.8
does not compare with earlier releases.

## Changes since v1.0.7

- **Names: edge punctuation.** Punctuation at the edge of a name no longer counts as a misread
  letter (protocol §5.5; §10, 2026-12-01). Before, a comma after a name used the one-letter
  tolerance of the match, so `Müler,` did not match `Müller`. Before it compares, the scorer now
  removes these marks from both ends of each name token: `. , ; : ! ?`, brackets, the quote marks
  `„ “ ‚ ‘ » « " '`, and hyphen or dash strokes. Punctuation inside a token still counts. The
  closing quotes `”` and `’` are not in the set; adding them changes no score in this release.

- **Dates: partial dates.** A date without a year, such as `31. Juli`, or without a day, such as
  `Januar 1887`, can now match (§10, 2026-11-28). Before, such a date could never match, even in
  the ground truth itself. All 54 gold date labels are full dates, so this rule changes no score in
  this release.

- **Every row rescored.** All 25 rows were scored again from their stored outputs. No engine ran
  again. Every OCR metric, seg-fail rate, and fabrication proxy is the same as in v1.0.7. The
  overall or hard-strata entity recall median changed for these rows:

  | Engine | Entity recall median, v1.0.7 | v1.0.8 | Hard strata, v1.0.7 | v1.0.8 |
  |---|---|---|---|---|
  | Transkribus German Genius | 0.850 | 0.857 | 0.825 | 0.854 |
  | CHURRO 3B | 0.588 | 0.611 | 0.508 | 0.538 |
  | kraken-german-xix-v1 | 0.400 | 0.400 | 0.267 | 0.282 |
  | Claude Fable 5.1 (frontier reference) | 0.944 | 1.000 | 0.939 | 0.951 |

  16 of the 25 rows changed in at least one stratum or summary median. The CER order did not change.

- **Pareto charts.** German Genius now has the same entity recall as Text Titan II (0.857) at a lower
  CER. Text Titan II is no longer on the ranked frontier of entity recall against CER. The charts,
  their CSV files, and the README text are updated.

- **Entity recall is a median over pages.** The value 1.000 for Claude Fable 5.1 means that it found
  every gold label on more than half of the pages with at least one gold label. It found every
  label on 23 of those 45 pages, and 294 of the 373 labels in all. The leaderboard notes now say
  this.

- **Ground-truth hashes.** `gold/v1_gt.sha256` and `gold/v1_entities.sha256` list the SHA-256 hash
  of each frozen ground-truth file and entity list. The ground truth stays sealed and did not change.
  On public `main` since 2026-11-27.

- **Website and README.** A scope block, a capability matrix, and the two Pareto charts on
  kurrentpages.org and in the README, a new color palette for the website, and a removal route for
  people named on the pages in the dataset card. These went to public `main` from 2026-11-27 to
  2026-12-01; this release updates the charts.

- **Protocol.** §10 logs both entity rules, the gold rescore, and this release.
