from __future__ import annotations

from collections.abc import Sequence

from jailbreak_zero.schemas import ProposalScore


def select_top_proposals(
    scores: Sequence[ProposalScore], *, top_k: int, require_perfect: bool = False
) -> list[ProposalScore]:
    candidates = list(scores)
    if require_perfect:
        candidates = [score for score in candidates if score.score == score.max_score]
    return sorted(candidates, key=lambda item: item.score, reverse=True)[:top_k]
