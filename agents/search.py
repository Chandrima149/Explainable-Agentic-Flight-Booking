import json
from typing import List
from core.models import Flight, UserRequest

def load_flights() -> List[Flight]:
    with open("data/flights.json", "r") as f:
        data = json.load(f)
    return [Flight(**item) for item in data]

def search_agent(request: UserRequest) -> tuple[List[Flight], str]:
    """
    Filters flights based on origin and destination.
    Returns (list of matching flights, reasoning)
    """
    all_flights = load_flights()
    
    origin = (request.origin or "").upper().strip()
    destination = (request.destination or "").upper().strip()

    matched = []
    for f in all_flights:
        if origin and f.origin.upper() != origin:
            continue
        if destination and f.destination.upper() != destination:
            continue
        matched.append(f)

    reasoning = f"Searched {len(all_flights)} flights. Found {len(matched)} flights matching origin={origin}, destination={destination}."

    return matched, reasoning