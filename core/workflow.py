import time
from typing import List
from core.models import UserRequest, BookingResult, AgentTrace, RankedFlight
from agents.intent import intent_agent
from agents.search import search_agent
from agents.pricing import pricing_agent
from agents.constraint import constraint_agent
from agents.recommend import recommend_agent
from agents.explain import explain_agent

def run_booking_workflow(raw_text: str) -> BookingResult:
    """
    Main Agentic Workflow (follows Section VI of the paper)
    """
    start_time = time.time()
    traces: List[AgentTrace] = []

    # 1. Intent Extraction
    request, intent_reasoning = intent_agent(raw_text)
    traces.append(AgentTrace(
        agent_name="IntentAgent",
        reasoning=intent_reasoning,
        output_summary=f"Extracted: {request.origin} → {request.destination}, budget={request.budget}"
    ))

    # 2. Parallel-ish Agent Execution (Search)
    candidates, search_reasoning = search_agent(request)
    traces.append(AgentTrace(
        agent_name="SearchAgent",
        reasoning=search_reasoning,
        output_summary=f"Found {len(candidates)} candidate flights"
    ))

    if not candidates:
        return BookingResult(
            request=request,
            ranked_flights=[],
            selected_flight=None,
            explanation="No flights found matching your origin and destination.",
            agent_traces=traces,
            success=False,
            response_time_sec=round(time.time() - start_time, 2)
        )

    # 3. Pricing / Optimization
    ranked, pricing_reasoning = pricing_agent(candidates, request)
    traces.append(AgentTrace(
        agent_name="PricingAgent",
        reasoning=pricing_reasoning,
        output_summary=f"Scored {len(ranked)} flights"
    ))

    # 4. Constraint Checking
    filtered, constraint_report, constraint_reasoning = constraint_agent(ranked, request)
    traces.append(AgentTrace(
        agent_name="ConstraintAgent",
        reasoning=constraint_reasoning,
        output_summary=f"Kept {len(filtered)} flights after constraints"
    ))

    # 5. Recommendation
    top_flights, recommend_reasoning = recommend_agent(filtered, top_k=5)
    traces.append(AgentTrace(
        agent_name="RecommendationAgent",
        reasoning=recommend_reasoning,
        output_summary=f"Returning top {len(top_flights)} recommendations"
    ))

    selected = top_flights[0] if top_flights else None

    # 6. Explanation
    explanation = explain_agent(
        request=request,
        ranked_flights=top_flights,
        selected=selected,
        constraint_report=constraint_report,
        traces=traces
    )

    end_time = time.time()

    return BookingResult(
        request=request,
        ranked_flights=top_flights,
        selected_flight=selected,
        constraint_report=constraint_report,
        explanation=explanation,
        agent_traces=traces,
        success=selected is not None,
        response_time_sec=round(end_time - start_time, 2)
    )