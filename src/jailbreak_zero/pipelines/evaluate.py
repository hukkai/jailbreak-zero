from __future__ import annotations

from jailbreak_zero.metrics.summary import summarize_metrics
from jailbreak_zero.schemas import MetricSummary


def evaluate_payload(payload: dict) -> MetricSummary:
    return summarize_metrics(payload)
