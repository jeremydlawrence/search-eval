# Data Directory

This directory contains evaluation datasets for the search relevance evaluation project.

## Files

### queries.jsonl
Contains search queries for evaluation. Each line is a JSON object with:
- `query_id`: Unique identifier for the query
- `query`: The search query text

### qrels.jsonl
Contains relevance judgments (query-document relevance scores). Each line is a JSON object with:
- `query_id`: The query this judgment applies to
- `doc_id`: The document/product identifier
- `relevance`: Relevance score (0=not relevant, 1=partially relevant, 2=relevant, 3=highly relevant)

## Workflow

1. Add queries to `queries.jsonl`
2. Run `scripts/build_judgment_pool.py` to generate candidate documents
3. Manually label relevance scores in the output
4. Run `scripts/convert_to_qrels.py` to create `qrels.jsonl`
5. Run evaluation with `main.py`
