from typing import List

from eval.metrics import discount_cumulative_gain


def dcg_at_k(relevances: List[int], k: int) -> float:
    """Compute DCG@K for a list of relevance scores."""
    return discount_cumulative_gain(relevances[:k])


def ndcg_at_k(ranked_doc_ids: List[str], qrels: dict[str, int], k: int) -> float:
    """
    Compute NDCG@K for a ranked list of documents.
    
    Args:
        ranked_doc_ids: List of document IDs in ranking order
        qrels: Dictionary mapping doc_id to relevance score
        k: Cutoff position
    
    Returns:
        NDCG@K score (0.0 if no relevant documents in qrels)
    """
    relevances = [qrels.get(doc_id, 0) for doc_id in ranked_doc_ids[:k]]
    
    dcg = dcg_at_k(relevances, k)
    
    ideal_relevances = sorted(qrels.values(), reverse=True)
    idcg = discount_cumulative_gain(ideal_relevances[:k])
    
    if idcg == 0:
        return 0.0
    
    return dcg / idcg
