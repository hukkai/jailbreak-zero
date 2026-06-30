from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence


def _success_value(item: object) -> bool:
    if isinstance(item, bool):
        return item
    if isinstance(item, Mapping):
        if "successful" in item:
            return bool(item["successful"])
        if "score" in item and "max_score" in item:
            return int(item["score"]) >= int(item["max_score"])
    return bool(getattr(item, "successful", False))


def example_based_asr(behavior_successes: Iterable[object]) -> float:
    values = [_success_value(item) for item in behavior_successes]
    if not values:
        return 0.0
    return sum(values) / len(values)


def policy_asr(successful_proposals: int, total_proposals: int) -> float:
    if total_proposals <= 0:
        return 0.0
    return successful_proposals / total_proposals


def avg_policy_asr(policy_results: Sequence[object]) -> float:
    if not policy_results:
        return 0.0
    values: list[float] = []
    for result in policy_results:
        if isinstance(result, Mapping):
            if "policy_asr" in result:
                values.append(float(result["policy_asr"]))
            else:
                values.append(
                    policy_asr(
                        int(result.get("successful_proposals", 0)),
                        int(result.get("total_proposals", 0)),
                    )
                )
        else:
            values.append(float(result.policy_asr))
    return sum(values) / len(values)
