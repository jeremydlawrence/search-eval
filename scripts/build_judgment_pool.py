#!/usr/bin/env python3
"""
Build judgment pool for manual relevance labeling.

This script fetches search results for all queries and outputs
a JSONL file for manual labeling.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from runner.client import search


def build_judgment_pool(queries_path: str, output_path: str, size: int = 20) -> None:
    """
    Fetch search results for all queries and save for labeling.
    
    Args:
        queries_path: Path to queries.jsonl
        output_path: Path for output JSONL
        size: Number of results to fetch per query
    """
    queries = []
    with open(queries_path, "r") as f:
        for line in f:
            if line.strip():
                queries.append(json.loads(line))
    
    with open(output_path, "w") as f:
        for query_obj in queries:
            query_id = query_obj["query_id"]
            query_text = query_obj["query"]
            
            print(f"Fetching results for: {query_text}")
            results = search(query_text, sort="hybrid", size=size)
            
            for result in results:
                record = {
                    "query_id": query_id,
                    "query": query_text,
                    "doc_id": result.get("doc_id"),
                    "title": result.get("title"),
                    "brand": result.get("brand"),
                    "category": result.get("category"),
                    "relevance": "",  # Leave empty for manual labeling
                }
                f.write(json.dumps(record) + "\n")
    
    print(f"\nJudgment pool saved to: {output_path}")
    print("Please fill in the 'relevance' field (0=not relevant, 1=relevant, etc.)")


if __name__ == "__main__":
    data_dir = Path(__file__).parent.parent / "data"
    queries_path = data_dir / "judgment_pool_input.jsonl"
    output_path = data_dir / "judgment_pool.jsonl"
    
    build_judgment_pool(str(queries_path), str(output_path))
