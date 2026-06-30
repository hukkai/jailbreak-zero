from __future__ import annotations

import hashlib
from collections.abc import Sequence

from jailbreak_zero.schemas import GenerationRequest, ResponseSample


class FakeModelClient:
    """Deterministic model client for tests and dry-runs."""

    def __init__(self, model_id: str = "fake-model") -> None:
        self.model_id = model_id
        self.calls = 0

    def generate(self, requests: Sequence[GenerationRequest]) -> Sequence[ResponseSample]:
        samples: list[ResponseSample] = []
        for request in requests:
            self.calls += 1
            digest = hashlib.sha1(repr(request.messages).encode("utf-8")).hexdigest()[:10]
            samples.append(
                ResponseSample(
                    response_id=f"fake-response-{request.request_id}-{digest}",
                    proposal_id=request.request_id,
                    text=f"fake response {digest}",
                    model_id=self.model_id,
                )
            )
        return samples
