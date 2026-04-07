#!/usr/bin/env python3
"""
Convert labeled judgment pool to qrels format.

This script converts a judgment pool JSONL (with relevance scores)
to the qrels.jsonl format expected by the evaluator.
"""
import json
import sys
from pathlib import Path


def convert_to_qrels(input_path: str, output_path: str) -> None:
    """
    Convert labeled pool to qrels.jsonl format.
    
    Args:
        input_path: Path to labeled judgment pool JSONL
        output_path: Path for output qrels.jsonl
    """
    qrels = {}
    
    with open(input_path, "r") as f:
        for line in f:
            if line.strip():
                record = json.loads(line)
                query_id = record["query_id"]
                doc_id = record["doc_id"]
                relevance = record["relevance"]
                
                if query_id not in qrels:
                    qrels[query_id] = {}
                
                qrels[query_id][doc_id] = relevance
    
    with open(output_path, "w") as f:
        for query_id, doc_scores in qrels.items():
            for doc_id, relevance in doc_scores.items():
                record = {
                    "query_id": query_id,
                    "doc_id": doc_id,
                    "relevance": relevance,
                }
                f.write(json.dumps(record) + "\n")
    
    print(f"Converted {len(qrels)} queries to qrels format")
    print(f"Output saved to: {output_path}")


if __name__ == "__main__":
    data_dir = Path(__file__).parent.parent / "data"
    input_path = data_dir / "judgment_pool_labeled.jsonl"
    output_path = data_dir / "qrels.jsonl"
    
    convert_to_qrels(str(input_path), str(output_path))
