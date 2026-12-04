"""Board metrics (§10, 2026-12-03): pooled rates and a confidence interval for the leaderboard.

Display-only aggregates. The ranking stays the median `cer_norm` (§5, §6).

- `cer_norm_micro`: character edits pooled over pages, divided by the pooled normalized
  reference length. A long page weighs more than a short one, and a page with a runaway
  output can lift it far above 1.
- `token_recall_micro`: of the normalized reference words, the share that the output also
  holds, as a multiset (order-free; a repeated word counts as often as it occurs).
- `token_overextraction_micro`: of the output words, the share with no counterpart in the
  reference multiset.
- `cer_norm_median_ci95`: 2.5 and 97.5 percentiles of the median `cer_norm` under a bootstrap
  that resamples whole source volumes (pages of one volume share hand, paper, and scan).

All rates read the text as scored: after the output map and, on cut pages, the loop guard.
"""

from __future__ import annotations

import random
from statistics import median

BOOTSTRAP_RESAMPLES = 10_000
BOOTSTRAP_SEED = 20261203
# Like a median, each bound is one page's score (or the mean of two). Below this many volumes
# the interval is not published, so it cannot stand in for a small-group page score.
MIN_VOLUMES = 5


def micro_rates(pages_scores: list[dict]) -> dict:
    counts = [score.get("alignment_counts") or {} for score in pages_scores]
    edits = sum(c.get("sub", 0) + c.get("del", 0) + c.get("ins", 0) for c in counts)
    reference = sum(c.get("equal", 0) + c.get("sub", 0) + c.get("del", 0) for c in counts)
    tok_ref = sum(score.get("tok_ref", 0) for score in pages_scores)
    tok_hyp = sum(score.get("tok_hyp", 0) for score in pages_scores)
    tok_matched = sum(score.get("tok_matched", 0) for score in pages_scores)
    has_tokens = all("tok_ref" in score for score in pages_scores)
    return {
        "cer_norm_micro": edits / reference if reference else None,
        "token_recall_micro": tok_matched / tok_ref if has_tokens and tok_ref else None,
        # An engine that outputs no word at all over-extracts nothing; its recall shows the loss.
        "token_overextraction_micro": (
            (tok_hyp - tok_matched) / tok_hyp if tok_hyp else 0.0
        ) if has_tokens and pages_scores else None,
    }


def median_ci95_by_volume(values_by_volume: dict[str, list[float]]) -> list[float] | None:
    """Volume-bootstrap 95 % interval of the median; None with fewer than MIN_VOLUMES volumes."""
    groups = [values_by_volume[key] for key in sorted(values_by_volume) if values_by_volume[key]]
    if len(groups) < MIN_VOLUMES:
        return None
    rng = random.Random(BOOTSTRAP_SEED)
    medians = []
    for _ in range(BOOTSTRAP_RESAMPLES):
        sample = [value for _ in groups for value in rng.choice(groups)]
        medians.append(median(sample))
    medians.sort()
    low = medians[int(0.025 * BOOTSTRAP_RESAMPLES)]
    high = medians[int(0.975 * BOOTSTRAP_RESAMPLES) - 1]
    return [low, high]
