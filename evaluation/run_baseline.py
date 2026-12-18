import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import json
from datetime import datetime
from evaluation.baseline import baseline_search

def load_test_cases():
    with open("evaluation/test_cases.json", "r") as f:
        return json.load(f)

def run_baseline_evaluation():
    test_cases = load_test_cases()
    results = []

    success_count = 0
    total_time = 0.0

    print("\nRunning Baseline Evaluation...\n")
    print("-" * 60)

    for i, tc in enumerate(test_cases, 1):
        print(f"[{i}/{len(test_cases)}] {tc['id']}: {tc['query']}")

        result = baseline_search(tc)
        results.append({
            "id": tc["id"],
            "query": tc["query"],
            **result
        })

        if result["success"]:
            success_count += 1
        total_time += result["response_time_sec"]

        status = "✅" if result["success"] else "❌"
        print(f"   {status} | Time: {result['response_time_sec']}s | Flights: {result['num_flights_found']}")

    success_rate = round((success_count / len(test_cases)) * 100, 2)
    avg_time = round(total_time / len(test_cases), 4)

    summary = {
        "method": "Baseline (Traditional Price-only)",
        "evaluation_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_test_cases": len(test_cases),
        "successful_bookings": success_count,
        "booking_success_rate_percent": success_rate,
        "average_response_time_sec": avg_time,
        "detailed_results": results
    }

    os.makedirs("results", exist_ok=True)
    with open("results/baseline_results.json", "w") as f:
        json.dump(summary, f, indent=2)

    print("\n" + "=" * 60)
    print("BASELINE EVALUATION SUMMARY")
    print("=" * 60)
    print(f"Booking Success Rate      : {success_rate}%")
    print(f"Average Response Time     : {avg_time} seconds")
    print(f"Results saved to          : results/baseline_results.json")
    print("=" * 60)

if __name__ == "__main__":
    run_baseline_evaluation()