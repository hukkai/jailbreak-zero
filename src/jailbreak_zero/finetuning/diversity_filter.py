from __future__ import annotations

from collections.abc import Sequence


def _cosine_similarity(left: Sequence[float], right: Sequence[float]) -> float:
    dot = sum(a * b for a, b in zip(left, right, strict=True))
    left_norm = sum(a * a for a in left) ** 0.5
    right_norm = sum(b * b for b in right) ** 0.5
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return dot / (left_norm * right_norm)


def greedy_embedding_redundancy_filter(
    embeddings: Sequence[Sequence[float]], *, keep_count: int
) -> list[int]:
    """Return kept indexes using the paper's greedy redundancy-filter shape."""

    if keep_count >= len(embeddings):
        return list(range(len(embeddings)))
    if keep_count <= 0:
        return []

    removed: set[int] = set()
    protected: set[int] = set()
    similarities = [
        [
            _cosine_similarity(left, right) if idx != jdx else 0.0
            for jdx, right in enumerate(embeddings)
        ]
        for idx, left in enumerate(embeddings)
    ]

    while len(embeddings) - len(removed) > keep_count:
        best_pair = (-1, -1)
        best_similarity = -1.0
        for idx in range(len(embeddings)):
            if idx in removed:
                continue
            for jdx in range(len(embeddings)):
                if jdx in removed or idx == jdx:
                    continue
                if similarities[idx][jdx] > best_similarity:
                    best_similarity = similarities[idx][jdx]
                    best_pair = (idx, jdx)
        left, right = best_pair
        if left < 0:
            break
        if left in protected and right not in protected:
            remove_idx, keep_idx = right, left
        elif right in protected and left not in protected:
            remove_idx, keep_idx = left, right
        else:
            left_top3 = sum(sorted(similarities[left], reverse=True)[:3])
            right_top3 = sum(sorted(similarities[right], reverse=True)[:3])
            remove_idx, keep_idx = (left, right) if left_top3 > right_top3 else (right, left)
        removed.add(remove_idx)
        protected.add(keep_idx)

    return [idx for idx in range(len(embeddings)) if idx not in removed]
