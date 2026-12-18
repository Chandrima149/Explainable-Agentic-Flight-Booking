import pandas as pd
import json
import random
from datetime import datetime, timedelta

# Mapping city names to IATA codes
CITY_TO_IATA = {
    "Delhi": "DEL",
    "Mumbai": "BOM",
    "Bangalore": "BLR",
    "Kolkata": "CCU",
    "Hyderabad": "HYD",
    "Chennai": "MAA",
    "Ahmedabad": "AMD",
    "Pune": "PNQ",
    "Jaipur": "JAI",
    "Lucknow": "LKO",
    "Goa": "GOI",
    "Kochi": "COK",
    "Guwahati": "GAU",
    "Patna": "PAT",
    "Chandigarh": "IXC",
    "Indore": "IDR",
    "Bhubaneswar": "BBI",
    "Coimbatore": "CJB",
    "Trivandrum": "TRV",
    "Nagpur": "NAG"
}

def convert_stops(stops_str):
    if stops_str == "zero":
        return 0
    elif stops_str == "one":
        return 1
    else:
        return 2

def main():
    print("Loading dataset...")
    df = pd.read_csv("data/Clean_Dataset.csv")

    print(f"Total rows in original dataset: {len(df)}")

    # We will sample a good number so the system stays fast
    # You can increase this later (e.g. 20000)
    SAMPLE_SIZE = 8000
    if len(df) > SAMPLE_SIZE:
        df = df.sample(n=SAMPLE_SIZE, random_state=42)
        print(f"Sampled {SAMPLE_SIZE} rows for better performance")

    flights = []
    base_date = datetime(2025, 11, 10)

    for idx, row in df.iterrows():
        origin = CITY_TO_IATA.get(row["source_city"])
        destination = CITY_TO_IATA.get(row["destination_city"])

        if not origin or not destination:
            continue  # skip unknown cities

        # Convert duration from hours to minutes
        duration_min = int(float(row["duration"]) * 60)

        # Create realistic departure time
        dep_hour = random.randint(5, 22)
        dep_min = random.choice([0, 15, 30, 45])
        departure = base_date.replace(hour=dep_hour, minute=dep_min)
        arrival = departure + timedelta(minutes=duration_min)

        # Convenience score (higher for non-stop and shorter flights)
        stops = convert_stops(row["stops"])
        convenience = 0.9 if stops == 0 else (0.6 if stops == 1 else 0.35)
        if duration_min < 120:
            convenience = min(1.0, convenience + 0.1)

        flight = {
            "flight_id": str(row["flight"]),
            "airline": str(row["airline"]).replace("_", " "),
            "origin": origin,
            "destination": destination,
            "departure": departure.strftime("%Y-%m-%d %H:%M"),
            "arrival": arrival.strftime("%Y-%m-%d %H:%M"),
            "duration_min": duration_min,
            "price": float(row["price"]),
            "stops": stops,
            "aircraft": "A320",  # not available in dataset
            "convenience_score": round(convenience, 2)
        }
        flights.append(flight)

    # Save
    with open("data/flights.json", "w") as f:
        json.dump(flights, f, indent=2)

    print(f"\nSuccessfully created data/flights.json")
    print(f"Total flights written: {len(flights)}")
    print("You can now run the booking system.")

if __name__ == "__main__":
    main()