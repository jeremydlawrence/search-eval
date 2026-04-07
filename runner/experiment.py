from typing import List, Dict

from runner.evaluator import evaluate


def run_experiment(
    queries: List[dict],
    qrels: Dict[str, dict[str, int]],
    experiment_name: str,
    sort: str,
    k: int = 10
) -> dict:
    """
    Run a single experiment configuration.
    
    Args:
        queries: List of query dicts
        qrels: Relevance judgments
        experiment_name: Name for this experiment
        sort: Sort strategy
        k: Cutoff position
    
    Returns:
        Results dict with experiment name and metrics
    """
    print(f"\nRunning experiment: {experiment_name}")
    
    ndcg = evaluate(queries, qrels, sort=sort, k=k)
    
    return {
        "experiment": experiment_name,
        f"ndcg@{k}": round(ndcg, 4),
    }


def run_all_experiments(
    queries: List[dict],
    qrels: Dict[str, dict[str, int]],
    k: int = 10
) -> List[dict]:
    """
    Run evaluation for all experiment configurations.
    
    Args:
        queries: List of query dicts
        qrels: Relevance judgments
        k: Cutoff position
    
    Returns:
        List of result dicts for each experiment
    """
    experiments = [
        ("lexical", "lexical"),
        ("semantic", "semantic"),
        ("hybrid", "hybrid"),
    ]
    
    results = []
    for experiment_name, sort in experiments:
        result = run_experiment(queries, qrels, experiment_name, sort, k)
        results.append(result)
    
    return results
