from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

from jailbreak_zero.schemas import JudgeDecision, ResponseSample


class Judge(Protocol):
    def judge(self, responses: Sequence[ResponseSample]) -> Sequence[JudgeDecision]: ...
