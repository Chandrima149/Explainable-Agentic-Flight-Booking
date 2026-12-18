from typing import List
from core.models import RankedFlight

def recommend_agent(filtered: List[RankedFlight], top_k: int = 5) -> tuple[List[RankedFlight], str]:
    """
    Returns top-k recommendations.
    """
    top = filtered[:top_k]

    reasoning = f"Selected top {len(top)} flights after constraint filtering and scoring."
    return top, reasoning