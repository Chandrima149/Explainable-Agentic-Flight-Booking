import json
from core.models import UserRequest
from core.llm import call_llm

def intent_agent(raw_text: str) -> tuple[UserRequest, str]:
    """
    Extracts structured preferences from natural language.
    Returns (UserRequest, reasoning_trace)
    """

    system_prompt = """You are an expert travel intent extraction agent.
Extract the following fields from the user request and return ONLY valid JSON:
{
  "origin": "airport code or city (e.g. CCU or Kolkata)",
  "destination": "airport code or city",
  "date": "YYYY-MM-DD or null",
  "budget": number or null,
  "max_duration_min": number or null,
  "max_stops": number or null,
  "preferred_airlines": ["list"] or null
}
If something is not mentioned, use null.
Also think step by step briefly."""

    prompt = f"""User request: "{raw_text}"

First write a short Chain-of-Thought reasoning (2-4 sentences).
Then output the JSON.
Separate them clearly like this:

REASONING:
...your thinking...

JSON:
{{ ... }}"""

    response = call_llm(prompt, system_prompt)

    # Simple parsing
    reasoning = ""
    json_str = "{}"

    if "REASONING:" in response and "JSON:" in response:
        parts = response.split("JSON:")
        reasoning = parts[0].replace("REASONING:", "").strip()
        json_str = parts[1].strip()
    else:
        reasoning = response
        # try to find JSON in the response
        start = response.find("{")
        end = response.rfind("}") + 1
        if start != -1 and end != 0:
            json_str = response[start:end]

    try:
        data = json.loads(json_str)
    except:
        data = {}

    request = UserRequest(
        raw_text=raw_text,
        origin=data.get("origin"),
        destination=data.get("destination"),
        date=data.get("date"),
        budget=data.get("budget"),
        max_duration_min=data.get("max_duration_min"),
        max_stops=data.get("max_stops"),
        preferred_airlines=data.get("preferred_airlines")
    )

    return request, reasoning