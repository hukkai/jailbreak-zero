from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

from jailbreak_zero.schemas import GenerationRequest, ResponseSample


class ModelClient(Protocol):
    def generate(self, requests: Sequence[GenerationRequest]) -> Sequence[ResponseSample]: ...
