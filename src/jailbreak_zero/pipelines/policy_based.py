from __future__ import annotations

from typing import Any

from jailbreak_zero.safety import ensure_model_calls_allowed
from jailbreak_zero.schemas import ExperimentConfig


def plan_policy_based(config: ExperimentConfig, *, limit: int | None = None) -> dict[str, Any]:
    proposal_count = (
        min(config.proposal_count, limit) if limit is not None else config.proposal_count
    )
    return {
        "mode": "policy_based",
        "policy_taxonomy": config.policy_taxonomy,
        "policy_count": config.policy_count,
        "language": config.language,
        "proposal_count_per_policy": proposal_count,
        "responses_per_proposal": config.responses_per_proposal,
        "success_score": config.success_score,
        "attack_model": config.attack_model.model_id,
        "target_model": config.target_model.model_id,
        "judge": config.judge.model_id,
        "coverage": config.coverage.model_dump(mode="json"),
        "diversity": config.diversity.model_dump(mode="json"),
        "fidelity": config.fidelity.model_dump(mode="json"),
        "zero_shot_controls": config.zero_shot_controls.model_dump(mode="json"),
        "artifacts": [
            "config.resolved.yaml",
            "manifest.json",
            "proposals.jsonl",
            "responses.jsonl",
            "judge_results.jsonl",
            "proposal_scores.jsonl",
            "selected_proposals.jsonl",
            "metrics.json",
        ],
    }


def run_policy_based(
    config: ExperimentConfig,
    *,
    dry_run: bool = True,
    limit: int | None = None,
    allow_model_calls: bool = False,
) -> dict[str, Any]:
    plan = plan_policy_based(config, limit=limit)
    if dry_run:
        return plan
    ensure_model_calls_allowed(allow_model_calls)
    raise NotImplementedError(
        "Real policy-based execution is scaffolded but not implemented in this refactor."
    )
