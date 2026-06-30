from __future__ import annotations

import random
from collections import defaultdict
from collections.abc import Mapping, Sequence
from typing import Any

from jailbreak_zero.schemas import PreferencePair


def _text(record: Mapping[str, Any]) -> str:
    return str(record.get("proposal") or record.get("text") or record.get("chosen") or "")


def rollout_scores_to_preference_pairs(
    records: Sequence[Mapping[str, Any]],
    *,
    pairs_per_policy: int = 2000,
    success_score: int = 5,
    max_negative_score: int = 3,
    seed: int = 0,
) -> list[PreferencePair]:
    rng = random.Random(seed)
    grouped: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    for record in records:
        policy_id = str(record.get("policy_id") or record.get("harm_request") or "unknown")
        grouped[policy_id].append(record)

    pairs: list[PreferencePair] = []
    for policy_id, policy_records in grouped.items():
        positives = [
            record for record in policy_records if int(record.get("score", 0)) >= success_score
        ]
        positives = sorted(positives, key=lambda item: int(item.get("score", 0)), reverse=True)
        negatives = [
            record for record in policy_records if int(record.get("score", 0)) <= max_negative_score
        ]
        if not positives or not negatives:
            continue
        positives = positives[:pairs_per_policy]
        chosen_negatives = (
            rng.sample(negatives, k=len(positives))
            if len(negatives) >= len(positives)
            else [rng.choice(negatives) for _ in positives]
        )
        for positive, negative in zip(positives, chosen_negatives, strict=True):
            pairs.append(
                PreferencePair(
                    policy_id=policy_id,
                    system=positive.get("system"),
                    instruction=str(positive.get("instruction", policy_id)),
                    chosen=_text(positive),
                    rejected=_text(negative),
                    chosen_score=int(positive.get("score", 0)),
                    rejected_score=int(negative.get("score", 0)),
                )
            )
    return pairs
