from typing import List, Dict, Any
from core.models import RankedFlight, UserRequest

def constraint_agent(ranked: List[RankedFlight], request: UserRequest) -> tuple[List[RankedFlight], Dict[str, Any], str]:
    """
    Applies hard and soft constraints.
    """
    report = {
        "total_before": len(ranked),
        "removed": [],
        "warnings": []
    }

    filtered = []

    for r in ranked:
        f = r.flight
        reasons = []

        # Hard constraints
        if request.budget and f.price > request.budget:
            report["removed"].append(f"{f.flight_id} (price {f.price} > budget {request.budget})")
            continue

        if request.max_duration_min and f.duration_min > request.max_duration_min:
            report["removed"].append(f"{f.flight_id} (duration {f.duration_min} > max {request.max_duration_min})")
            continue

        if request.max_stops is not None and f.stops > request.max_stops:
            report["removed"].append(f"{f.flight_id} (stops {f.stops} > max {request.max_stops})")
            continue

        # Soft preference
        if request.preferred_airlines and f.airline not in request.preferred_airlines:
            reasons.append(f"Not in preferred airlines {request.preferred_airlines}")

        r.reasons = reasons
        filtered.append(r)

    report["total_after"] = len(filtered)

    reasoning = f"Applied constraints. Kept {len(filtered)}/{report['total_before']} flights. Removed {len(report['removed'])} flights."
    return filtered, report, reasoning