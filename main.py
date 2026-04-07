#!/usr/bin/env python3
"""
Search Relevance Evaluation

Evaluate OpenSearch search relevance using NDCG@K metrics.
"""
import json
from pathlib import Path

from runner.experiment import run_all_experiments


def load_queries(path: str) -> list[dict]:
    """Load queries from JSONL file."""
    queries = []
    with open(path, "r") as f:
        for line in f:
            if line.strip():
                queries.append(json.loads(line))
    return queries


def load_qrels(path: str) -> dict[str, dict[str, int]]:
    """Load qrels from JSONL file into nested dict."""
    qrels = {}
    with open(path, "r") as f:
        for line in f:
            if line.strip():
                record = json.loads(line)
                query_id = record["query_id"]
                doc_id = record["doc_id"]
                relevance = record["relevance"]
                
                if query_id not in qrels:
                    qrels[query_id] = {}
                qrels[query_id][doc_id] = relevance
    return qrels


def main():
    project_root = Path(__file__).parent
    queries_path = project_root / "data" / "queries.jsonl"
    qrels_path = project_root / "data" / "qrels.jsonl"
    
    print("Loading queries...")
    queries = load_queries(str(queries_path))
    print(f"Loaded {len(queries)} queries")
    
    print("\nLoading relevance judgments...")
    qrels = load_qrels(str(qrels_path))
    print(f"Loaded qrels for {len(qrels)} queries")
    
    print("\n" + "=" * 50)
    print("Running Evaluation")
    print("=" * 50)
    
    results = run_all_experiments(queries, qrels, k=10)
    
    print("\n" + "=" * 50)
    print("Results Summary")
    print("=" * 50)
    for result in results:
        print(f"  {result['experiment']}: NDCG@10 = {result['ndcg@10']:.4f}")


if __name__ == "__main__":
    main()
