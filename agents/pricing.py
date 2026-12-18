from typing import List
from core.models import Flight, UserRequest, RankedFlight

def pricing_agent(flights: List[Flight], request: UserRequest) -> tuple[List[RankedFlight], str]:
    """
    Multi-objective scoring (as in the paper).
    score = w1*price_norm + w2*duration_norm - w3*convenience
    """
    if not flights:
        return [], "No flights to score."

    # Default weights (can be overridden by request.weights)
    w_price = 0.50
    w_duration = 0.30
    w_conv = 0.20

    if request.weights:
        w_price = request.weights.get("price", 0.50)
        w_duration = request.weights.get("duration", 0.30)
        w_conv = request.weights.get("convenience", 0.20)

    # Normalize
    prices = [f.price for f in flights]
    durations = [f.duration_min for f in flights]

    min_p, max_p = min(prices), max(prices)
    min_d, max_d = min(durations), max(durations)

    ranked = []
    for f in flights:
        price_norm = (f.price - min_p) / (max_p - min_p + 1e-6)
        dur_norm = (f.duration_min - min_d) / (max_d - min_d + 1e-6)
        
        # Lower score is better
        score = (w_price * price_norm) + (w_duration * dur_norm) - (w_conv * f.convenience_score)
        
        ranked.append(RankedFlight(
            flight=f,
            score=round(score, 4),
            rank=0,
            reasons=[]
        ))

    # Sort by score (lower is better)
    ranked.sort(key=lambda x: x.score)

    for i, r in enumerate(ranked):
        r.rank = i + 1

    reasoning = f"Scored {len(ranked)} flights using weights: price={w_price}, duration={w_duration}, convenience={w_conv}. Lower score is better."
    return ranked, reasoning