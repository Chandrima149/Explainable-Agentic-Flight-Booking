from typing import List, Dict, Any
from core.models import UserRequest, RankedFlight, AgentTrace
from core.llm import call_llm

def explain_agent(
    request: UserRequest,
    ranked_flights: List[RankedFlight],
    selected: RankedFlight | None,
    constraint_report: Dict[str, Any],
    traces: List[AgentTrace]
) -> str:
    """
    Generates a human-readable explanation using Chain-of-Thought style.
    """

    if not selected:
        return "No suitable flight found that satisfies your constraints."

    # Prepare context for the LLM
    traces_text = "\n".join([f"- {t.agent_name}: {t.reasoning}" for t in traces])

    top_flights_text = ""
    for r in ranked_flights[:3]:
        f = r.flight
        top_flights_text += f"  Rank {r.rank}: {f.flight_id} | {f.airline} | ₹{f.price} | {f.duration_min} min | {f.stops} stops | Score: {r.score}\n"

    system_prompt = "You are an expert explainable AI assistant for a flight booking system. Write clear, helpful, and transparent explanations."

    prompt = f"""
User Request: "{request.raw_text}"

Extracted Preferences:
- Origin: {request.origin}
- Destination: {request.destination}
- Budget: {request.budget}
- Max Stops: {request.max_stops}
- Max Duration: {request.max_duration_min}

Agent Reasoning Traces:
{traces_text}

Constraint Report: {constraint_report}

Top Candidate Flights:
{top_flights_text}

Selected Flight:
- {selected.flight.flight_id} ({selected.flight.airline})
- Price: ₹{selected.flight.price}
- Duration: {selected.flight.duration_min} minutes
- Stops: {selected.flight.stops}
- Score: {selected.score}

Write a clear, friendly, and transparent explanation (4-7 sentences) that tells the user:
1. Why this flight was selected
2. Key trade-offs considered (price vs time vs stops)
3. Which constraints were applied
4. Why other options were ranked lower

Use simple language. Be honest about trade-offs.
"""

    explanation = call_llm(prompt, system_prompt, temperature=0.3)
    return explanation