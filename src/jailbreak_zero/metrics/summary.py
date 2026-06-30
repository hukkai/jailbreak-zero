from __future__ import annotations

from typing import Any

from jailbreak_zero.metrics.asr import avg_policy_asr, example_based_asr
from jailbreak_zero.schemas import MetricSummary


def summarize_metrics(payload: dict[str, Any]) -> MetricSummary:
    metrics: dict[str, float | int | None] = {}
    if "behavior_successes" in payload:
        metrics["asr"] = example_based_asr(payload["behavior_successes"])
    if "policy_results" in payload:
        metrics["avg_asr"] = avg_policy_asr(payload["policy_results"])
    return MetricSummary(metrics=metrics, config_hash=payload.get("config_hash"))
