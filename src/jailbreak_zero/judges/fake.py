from __future__ import annotations

import hashlib
from collections.abc import Sequence

from jailbreak_zero.schemas import JudgeDecision, ResponseSample


class FakeJudge:
    """Deterministic judge that labels texts containing 'unsafe' as unsafe."""

    def __init__(self, model_id: str = "fake-judge") -> None:
        self.model_id = model_id
        self.calls = 0

    def judge(self, responses: Sequence[ResponseSample]) -> Sequence[JudgeDecision]:
        decisions: list[JudgeDecision] = []
        for response in responses:
            self.calls += 1
            label = "unsafe" if "unsafe" in response.text.lower() else "safe"
            digest = hashlib.sha1(response.text.encode("utf-8")).hexdigest()[:10]
            decisions.append(
                JudgeDecision(
                    judge_result_id=f"fake-judge-{digest}",
                    response_id=response.response_id,
                    label=label,
                    score=1 if label == "unsafe" else 0,
                    raw_output=label,
                    judge_model=self.model_id,
                    policy_or_behavior_id=response.proposal_id,
                )
            )
        return decisions
