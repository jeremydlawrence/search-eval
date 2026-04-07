import requests
from typing import List

BASE_URL = "http://localhost:8081/v1/product/search"


def search(query: str, sort: str = "hybrid", size: int = 10) -> List[dict]:
    """
    Call the search API and return results.
    
    Args:
        query: Search query string
        sort: Sort strategy ("lexical", "semantic", or "hybrid")
        size: Number of results to return
    
    Returns:
        List of result documents
    """
    params = {
        "query": query,
        "sort": sort,
        "size": size,
        "from": 0,
    }
    
    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    
    data = response.json()
    return data.get("results", [])
