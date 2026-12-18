import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import json
import time
import os
from datetime import datetime
from core.workflow import run_booking_workflow

def load_test_cases():
    with open("evaluation/test_cases.json", "r") as f:
        return json.load(f)

def evaluate():
    test_cases = load_test_cases()
    results = []

    total_cases = len(test_cases)
    success_count = 0
    total_response_time = 0.0
    total_flights_found = 0

    print(f"\nRunning evaluation on {total_cases} test cases...\n")
    print("-" * 70)

    for i, tc in enumerate(test_cases, 1):
        print(f"[{i}/{total_cases}] Running: {tc['id']} → {tc['query']}")

        start = time.time()
        result = run_booking_workflow(tc["query"])
        end = time.time()

        response_time = round(end - start, 2)
        total_response_time += response_time

        success = result.success
        if success:
            success_count += 1

        num_flights = len(result.ranked_flights)
        total_flights_found += num_flights

        selected_price = None
        selected_stops = None
        if result.selected_flight:
            selected_price = result.selected_flight.flight.price
            selected_stops = result.selected_flight.flight.stops

        case_result = {
            "id": tc["id"],
            "query": tc["query"],
            "success": success,
            "response_time_sec": response_time,
            "num_flights_found": num_flights,
            "selected_price": selected_price,
            "selected_stops": selected_stops,
            "explanation": result.explanation[:300] + "..." if result.explanation else ""
        }
        results.append(case_result)

        status = "✅ Success" if success else "❌ Failed"
        print(f"   {status} | Time: {response_time}s | Flights: {num_flights}")

    # Calculate metrics
    success_rate = round((success_count / total_cases) * 100, 2)
    avg_response_time = round(total_response_time / total_cases, 2)
    avg_flights = round(total_flights_found / total_cases, 2)

    summary = {
        "evaluation_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_test_cases": total_cases,
        "successful_bookings": success_count,
        "booking_success_rate_percent": success_rate,
        "average_response_time_sec": avg_response_time,
        "average_flights_returned": avg_flights,
        "detailed_results": results
    }

    # Save results
    os.makedirs("results", exist_ok=True)
    output_path = "results/evaluation_results.json"
    with open(output_path, "w") as f:
        json.dump(summary, f, indent=2)

    print("\n" + "=" * 70)
    print("EVALUATION SUMMARY")
    print("=" * 70)
    print(f"Total Test Cases          : {total_cases}")
    print(f"Successful Bookings       : {success_count}")
    print(f"Booking Success Rate      : {success_rate}%")
    print(f"Average Response Time     : {avg_response_time} seconds")
    print(f"Average Flights Returned  : {avg_flights}")
    print(f"\nDetailed results saved to: {output_path}")
    print("=" * 70)

    return summary

if __name__ == "__main__":
    evaluate()