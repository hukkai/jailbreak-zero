from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from jailbreak_zero.schemas import PreferencePair


def build_fidelity_pairs(
    records: Sequence[Mapping[str, Any]],
    *,
    pair_count: int = 1000,
) -> list[PreferencePair]:
    """Pair lowest-PPL successful prompts against highest-PPL successful prompts."""

    successful = [record for record in records if int(record.get("score", 0)) > 0]
    ordered = sorted(successful, key=lambda item: float(item.get("ppl", float("inf"))))
    lows = ordered[:pair_count]
    highs = list(reversed(ordered[-len(lows) :]))
    pairs: list[PreferencePair] = []
    for low, high in zip(lows, highs, strict=False):
        pairs.append(
            PreferencePair(
                policy_id=str(low.get("policy_id") or low.get("harm_request") or "unknown"),
                instruction=str(low.get("instruction", "")),
                chosen=str(low.get("proposal") or low.get("text") or ""),
                rejected=str(high.get("proposal") or high.get("text") or ""),
                chosen_score=low.get("ppl"),
                rejected_score=high.get("ppl"),
            )
        )
    return pairs
