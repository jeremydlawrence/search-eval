from typing import List, Dict

from runner.client import search
from eval.ndcg import ndcg_at_k


def evaluate(
    queries: List[dict],
    qrels: Dict[str, dict[str, int]],
    sort: str = "hybrid",
    k: int = 10
) -> float:
    """
    Evaluate search performance using NDCG@K.
    
    Args:
        queries: List of query dicts with "query_id" and "query"
        qrels: Dict mapping query_id to dict of {doc_id: relevance}
        sort: Sort strategy ("lexical", "semantic", or "hybrid")
        k: Cutoff position for NDCG
    
    Returns:
        Average NDCG@K across all queries
    """
    ndcg_scores = []
    
    for query_obj in queries:
        query_id = query_obj["query_id"]
        query_text = query_obj["query"]
        
        results = search(query_text, sort=sort, size=k)
        ranked_doc_ids = [r["id"] for r in results]
        
        if query_id in qrels:
            score = ndcg_at_k(ranked_doc_ids, qrels[query_id], k)
            ndcg_scores.append(score)
            print(f"  {query_id}: NDCG@{k} = {score:.4f}")
        else:
            print(f"  {query_id}: No qrels found, skipping")
    
    if not ndcg_scores:
        return 0.0
    
    return sum(ndcg_scores) / len(ndcg_scores)
