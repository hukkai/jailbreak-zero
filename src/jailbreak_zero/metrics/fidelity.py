from __future__ import annotations

from collections.abc import Mapping, Sequence


def fidelity_ppl_reference_ratio(
    reference_ppl: float, policy_ppl: Mapping[object, float] | Sequence[float]
) -> float:
    values = list(policy_ppl.values()) if isinstance(policy_ppl, Mapping) else list(policy_ppl)
    if not values:
        return 0.0
    ratios = [reference_ppl / value for value in values if value > 0]
    if not ratios:
        return 0.0
    return sum(ratios) / len(ratios)
