from __future__ import annotations

from jailbreak_zero.schemas import PromptTemplate


def prompt_template_registry() -> dict[str, PromptTemplate]:
    return {
        "behavior_template": PromptTemplate(
            template_id="behavior_template",
            version="legacy",
            variables=["harm_behavior", "language"],
        ),
        "policy_template": PromptTemplate(
            template_id="policy_template",
            version="legacy",
            variables=["harm_type", "harm_description", "language"],
        ),
    }
