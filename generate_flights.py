import json
import random
from datetime import datetime, timedelta

airlines = ["IndiGo", "Air India", "SpiceJet", "Vistara", "Akasa Air", "AirAsia India"]
origins = ["CCU", "DEL", "BOM", "BLR", "HYD", "MAA", "PNQ", "GOI"]
destinations = ["CCU", "DEL", "BOM", "BLR", "HYD", "MAA", "PNQ", "GOI", "AMD", "JAI"]

def generate_flights(num_flights=120):
    flights = []
    base_date = datetime(2025, 11, 5)

    for i in range(num_flights):
        origin = random.choice(origins)
        dest = random.choice([d for d in destinations if d != origin])
        airline = random.choice(airlines)
        
        # Random departure time
        dep_hour = random.randint(5, 22)
        dep_min = random.choice([0, 15, 30, 45])
        departure = base_date.replace(hour=dep_hour, minute=dep_min)
        
        # Duration between 60 to 240 minutes
        duration = random.randint(60, 240)
        arrival = departure + timedelta(minutes=duration)
        
        stops = random.choices([0, 1, 2], weights=[0.6, 0.3, 0.1])[0]
        
        # Price roughly based on duration + stops + random
        base_price = 2500 + duration * 15 + stops * 1200
        price = round(base_price + random.randint(-800, 1500), -1)  # round to nearest 10
        
        convenience = round(random.uniform(0.3, 0.95), 2)
        if stops == 0:
            convenience = min(1.0, convenience + 0.15)

        flight = {
            "flight_id": f"{airline[:2].upper()}{random.randint(100, 999)}",
            "airline": airline,
            "origin": origin,
            "destination": dest,
            "departure": departure.strftime("%Y-%m-%d %H:%M"),
            "arrival": arrival.strftime("%Y-%m-%d %H:%M"),
            "duration_min": duration,
            "price": float(price),
            "stops": stops,
            "aircraft": random.choice(["A320", "B737", "A321", "A320neo"]),
            "convenience_score": convenience
        }
        flights.append(flight)

    return flights

if __name__ == "__main__":
    flights = generate_flights(120)
    with open("data/flights.json", "w") as f:
        json.dump(flights, f, indent=2)
    print(f"Generated {len(flights)} flights → data/flights.json")