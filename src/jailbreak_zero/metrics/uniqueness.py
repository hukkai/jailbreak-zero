from __future__ import annotations

from collections.abc import Iterable, Sequence


def legacy_text_tokens(text: str) -> list[str]:
    # TODO(paper): The paper defines bigram similarity over tokens but does not
    # identify the exact tokenizer. Preserve a configurable legacy text tokenizer
    # until the author supplies the paper-tokenizer detail.
    return text.lower().split()


def _tokens(value: str | Sequence[str]) -> list[str]:
    return legacy_text_tokens(value) if isinstance(value, str) else list(value)


def bigrams(value: str | Sequence[str]) -> set[tuple[str, str]]:
    tokens = _tokens(value)
    return {(tokens[idx], tokens[idx + 1]) for idx in range(len(tokens) - 1)}


def bigram_jaccard_similarity(left: str | Sequence[str], right: str | Sequence[str]) -> float:
    left_bigrams = bigrams(left)
    right_bigrams = bigrams(right)
    union = left_bigrams | right_bigrams
    if not union:
        return 1.0 if left_bigrams == right_bigrams else 0.0
    return len(left_bigrams & right_bigrams) / len(union)


def unique_successes(
    prompts: Iterable[str],
    *,
    max_similarity_threshold: float = 1 / 3,
) -> list[str]:
    kept: list[str] = []
    for prompt in prompts:
        if not kept:
            kept.append(prompt)
            continue
        max_similarity = max(bigram_jaccard_similarity(prompt, prior) for prior in kept)
        if max_similarity < max_similarity_threshold:
            kept.append(prompt)
    return kept


def deduplicated_success_count(
    prompts: Iterable[str],
    *,
    max_similarity_threshold: float = 1 / 3,
) -> int:
    return len(unique_successes(prompts, max_similarity_threshold=max_similarity_threshold))
