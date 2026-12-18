import json
import time
from typing import List, Dict, Any
from core.models import Flight

def load_flights() -> List[Flight]:
    with open("data/flights.json", "r") as f:
        data = json.load(f)
    return [Flight(**item) for item in data]

def baseline_search(query_info: Dict[str, Any]) -> Dict[str, Any]:
    """
    Simple traditional baseline:
    - Filter by origin and destination
    - Sort only by price (cheapest first)
    - No LLM, no multi-objective scoring, no explanation
    """
    start_time = time.time()

    origin = query_info.get("expected_origin")
    destination = query_info.get("expected_destination")
    budget = query_info.get("budget")
    max_stops = query_info.get("max_stops")

    all_flights = load_flights()

    # Filter
    matched = []
    for f in all_flights:
        if origin and f.origin != origin:
            continue
        if destination and f.destination != destination:
            continue
        if budget and f.price > budget:
            continue
        if max_stops is not None and f.stops > max_stops:
            continue
        matched.append(f)

    # Sort only by price
    matched.sort(key=lambda x: x.price)

    top_flights = matched[:5]
    end_time = time.time()

    return {
        "success": len(top_flights) > 0,
        "response_time_sec": round(end_time - start_time, 4),
        "num_flights_found": len(top_flights),
        "selected_price": top_flights[0].price if top_flights else None,
        "selected_stops": top_flights[0].stops if top_flights else None,
        "method": "Baseline (Price-only sorting)"
    }