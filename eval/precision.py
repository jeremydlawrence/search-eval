from typing import List, Optional

from eval.metrics import get_relevance


def precision_at_k(
    ranked_doc_ids: List[str],
    qrels: dict[str, int],
    k: int,
    rel_threshold: int = 1
) -> float:
    """
    Compute Precision@K.
    
    Args:
        ranked_doc_ids: List of document IDs in ranking order
        qrels: Dictionary mapping doc_id to relevance score
        k: Cutoff position
        rel_threshold: Minimum relevance score to count as relevant (default: 1)
    
    Returns:
        Precision@K score
    """
    if k <= 0:
        return 0.0
    
    top_k = ranked_doc_ids[:k]
    relevant_count = sum(
        1 for doc_id in top_k
        if get_relevance(doc_id, qrels) >= rel_threshold
    )
    
    return relevant_count / k


def mean_reciprocal_rank(
    ranked_doc_ids: List[str],
    qrels: dict[str, int],
    rel_threshold: int = 1
) -> float:
    """
    Compute Mean Reciprocal Rank (MRR).
    
    Args:
        ranked_doc_ids: List of document IDs in ranking order
        qrels: Dictionary mapping doc_id to relevance score
        rel_threshold: Minimum relevance score to count as relevant (default: 1)
    
    Returns:
        MRR score (0.0 if no relevant document found)
    """
    for i, doc_id in enumerate(ranked_doc_ids, start=1):
        if get_relevance(doc_id, qrels) >= rel_threshold:
            return 1.0 / i
    
    return 0.0
