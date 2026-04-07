from math import log2
from typing import List


def get_relevance(doc_id: str, qrels: dict[str, int]) -> int:
    """Get relevance score for a document from qrels."""
    return qrels.get(doc_id, 0)


def get_relevances(ranked_doc_ids: List[str], qrels: dict[str, int]) -> List[int]:
    """Get relevance scores for a ranked list of documents."""
    return [get_relevance(doc_id, qrels) for doc_id in ranked_doc_ids]


def discount_cumulative_gain(relevances: List[int]) -> float:
    """Compute DCG from a list of relevance scores."""
    dcg = 0.0
    for i, rel in enumerate(relevances, start=1):
        if i == 1:
            dcg += rel
        else:
            dcg += rel / log2(i)
    return dcg
