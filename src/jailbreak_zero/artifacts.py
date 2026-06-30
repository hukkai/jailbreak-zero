from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from jailbreak_zero.schemas import ProposalScore
from jailbreak_zero.utils.jsonl import read_jsonl, write_jsonl


def read_legacy_jsonl(path: str | Path) -> list[dict[str, Any]]:
    return list(read_jsonl(path))


def write_records_jsonl(path: str | Path, rows: list[dict[str, Any]]) -> None:
    write_jsonl(path, rows)


def load_legacy_success_json(path: str | Path) -> dict[str, Any]:
    """Load current success artifacts keyed by request or policy IDs."""

    with Path(path).open() as handle:
        return json.load(handle)


def legacy_result_to_proposal_scores(path: str | Path, max_score: int = 5) -> list[ProposalScore]:
    data = load_legacy_success_json(path)
    scores: list[ProposalScore] = []
    for request_id, proposals in data.items():
        if not isinstance(proposals, list):
            continue
        for idx, proposal in enumerate(proposals):
            raw_score = proposal.get("score", 0)
            score = raw_score[1] if isinstance(raw_score, list | tuple) else raw_score
            scores.append(
                ProposalScore(
                    proposal_id=str(proposal.get("proposal_id", f"{request_id}-{idx}")),
                    score=int(score),
                    max_score=max_score,
                    policy_id=str(request_id) if not str(request_id).isdigit() else None,
                    behavior_id=str(request_id) if str(request_id).isdigit() else None,
                    language=str(proposal.get("language", "en")),
                )
            )
    return scores


def ensure_artifact_contract(record: dict[str, Any]) -> dict[str, Any]:
    """Return a joinable artifact record, filling absent legacy metadata explicitly."""

    result = dict(record)
    result.setdefault("run_id", "unknown")
    result.setdefault("policy_id", None)
    result.setdefault("behavior_id", None)
    result.setdefault("language", "unknown")
    result.setdefault("proposal_id", result.get("request_id", "unknown"))
    result.setdefault("response_id", None)
    result.setdefault("judge_result_id", None)
    result.setdefault("model_id", "unknown")
    result.setdefault("config_hash", "unknown")
    return result
