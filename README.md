# Search Relevance Evaluation

Evaluate OpenSearch search relevance using NDCG@K metrics. Compare lexical, semantic, and hybrid search strategies.

## Quick Start

```bash
pip install -r requirements.txt

python main.py
```

## Project Structure

```
search-eval/
├── data/           # Evaluation datasets
├── eval/           # Evaluation metrics
├── runner/         # API client and evaluation logic
├── scripts/        # Utility scripts
├── experiments/    # Experiment results
└── main.py        # Entry point
```

## Workflow

### 1. Add Queries

Edit `data/queries.jsonl` with your test queries:

```jsonl
{"query_id": "q1", "query": "red running shoes"}
{"query_id": "q2", "query": "wireless bluetooth headphones"}
```

### 2. Generate Judgment Pool

Fetch candidate documents for manual labeling:

```bash
python scripts/build_judgment_pool.py
```

This creates `data/judgment_pool.jsonl` with candidate documents.

### 3. Label Relevance

Open `judgment_pool.jsonl` and fill in relevance scores:
- `0` = Not relevant
- `1` = Partially relevant
- `2` = Relevant
- `3` = Highly relevant

Save as `judgment_pool_labeled.jsonl`.

### 4. Convert to QRELs

Convert labeled pool to qrels format:

```bash
python scripts/convert_to_qrels.py
```

This creates `data/qrels.jsonl`.

### 5. Run Evaluation

```bash
python main.py
```

Output:
```
==================================================
Results Summary
==================================================
  lexical: NDCG@10 = 0.5234
  semantic: NDCG@10 = 0.6812
  hybrid: NDCG@10 = 0.8234
```

## Evaluation Metrics

- **NDCG@K**: Normalized Discounted Cumulative Gain at K
- **Precision@K**: Fraction of relevant docs in top K
- **MRR**: Mean Reciprocal Rank

## API Configuration

The search API endpoint is configured in `runner/client.py`:

```python
BASE_URL = "http://localhost:8081/v1/product/search"
```

Update this if your API runs on a different host/port.
