from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime

class UserRequest(BaseModel):
    raw_text: str
    origin: Optional[str] = None
    destination: Optional[str] = None
    date: Optional[str] = None
    budget: Optional[float] = None
    max_duration_min: Optional[int] = None
    max_stops: Optional[int] = None
    preferred_airlines: Optional[List[str]] = None
    weights: Optional[Dict[str, float]] = None  # e.g. {"price": 0.5, "duration": 0.3, "convenience": 0.2}

class Flight(BaseModel):
    flight_id: str
    airline: str
    origin: str
    destination: str
    departure: str          # ISO format or "2025-11-05 08:30"
    arrival: str
    duration_min: int
    price: float
    stops: int
    aircraft: Optional[str] = None
    convenience_score: float = 0.5   # 0 to 1

class RankedFlight(BaseModel):
    flight: Flight
    score: float
    rank: int
    reasons: List[str] = []

class AgentTrace(BaseModel):
    agent_name: str
    reasoning: str
    output_summary: str

class BookingResult(BaseModel):
    request: UserRequest
    ranked_flights: List[RankedFlight]
    selected_flight: Optional[RankedFlight] = None
    constraint_report: Dict[str, Any] = {}
    explanation: str = ""
    agent_traces: List[AgentTrace] = []
    success: bool = False
    response_time_sec: float = 0.0