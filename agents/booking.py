# import random
# import string
# from datetime import datetime
# from typing import Dict, Any, Optional
# from core.models import RankedFlight, UserRequest
# from core.llm import call_llm


# def generate_pnr(length: int = 6) -> str:
#     """Generate a realistic-looking PNR (Booking Reference)"""
#     return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))


# def booking_agent(
#     selected_flight: RankedFlight,
#     request: UserRequest,
#     passenger_name: str = "Passenger",
#     passenger_email: str = "passenger@example.com",
#     passenger_phone: str = "9999999999"
# ) -> Dict[str, Any]:
#     """
#     Booking Agent
#     - Receives the final recommended flight
#     - Validates passenger details (basic)
#     - Simulates availability check
#     - Simulates booking process
#     - Generates PNR
#     - Returns confirmation + reasoning
#     """

#     reasoning_parts = []

#     # 1. Basic validation
#     if not selected_flight:
#         return {
#             "success": False,
#             "message": "No flight selected for booking.",
#             "pnr": None,
#             "reasoning": "Booking failed because no flight was selected."
#         }

#     reasoning_parts.append(f"Received selected flight: {selected_flight.flight.flight_id} ({selected_flight.flight.airline})")

#     # 2. Validate passenger details (simple checks)
#     if len(passenger_name.strip()) < 3:
#         return {
#             "success": False,
#             "message": "Invalid passenger name.",
#             "pnr": None,
#             "reasoning": "Passenger name is too short."
#         }

#     reasoning_parts.append(f"Passenger details validated: {passenger_name}")

#     # 3. Simulate availability re-check (90% chance available)
#     # is_available = random.random() < 0.90
#     is_available = random.random() < 0.95

#     if not is_available:
#         reasoning_parts.append("Availability re-check failed. Seat no longer available.")
#         return {
#             "success": False,
#             "message": "Sorry, this flight is no longer available. Please choose another flight.",
#             "pnr": None,
#             "reasoning": " | ".join(reasoning_parts)
#         }

#     reasoning_parts.append("Availability re-check passed. Seats are available.")

#     # 4. Simulate booking process
#     pnr = generate_pnr()
#     booking_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#     reasoning_parts.append(f"Booking successfully completed. Generated PNR: {pnr}")

#     # 5. Create confirmation
#     confirmation = {
#         "success": True,
#         "message": "Booking confirmed successfully!",
#         "pnr": pnr,
#         "booking_time": booking_time,
#         "passenger_name": passenger_name,
#         "passenger_email": passenger_email,
#         "passenger_phone": passenger_phone,
#         "flight": {
#             "flight_id": selected_flight.flight.flight_id,
#             "airline": selected_flight.flight.airline,
#             "origin": selected_flight.flight.origin,
#             "destination": selected_flight.flight.destination,
#             "departure": selected_flight.flight.departure,
#             "arrival": selected_flight.flight.arrival,
#             "price": selected_flight.flight.price,
#             "stops": selected_flight.flight.stops
#         },
#         "reasoning": " | ".join(reasoning_parts)
#     }

#     return confirmation


import random
import string
import uuid
import re
from datetime import datetime
from typing import Dict, Any

from core.models import RankedFlight, UserRequest


def generate_pnr(length=6):
    return "".join(
        random.choices(string.ascii_uppercase + string.digits, k=length)
    )


def generate_seat():
    row = random.randint(5, 30)
    seat = random.choice(["A", "B", "C", "D", "E", "F"])
    return f"{row}{seat}"


def booking_agent(
    selected_flight: RankedFlight,
    request: UserRequest,
    passenger_name: str,
    passenger_email: str,
    passenger_phone: str
) -> Dict[str, Any]:

    if not selected_flight:
        return {
            "success": False,
            "message": "No flight selected."
        }

    if len(passenger_name.strip()) < 3:
        return {
            "success": False,
            "message": "Please enter a valid passenger name."
        }

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", passenger_email):
        return {
            "success": False,
            "message": "Please enter a valid email address."
        }

    digits = re.sub(r"\D", "", passenger_phone)
    if not 10 <= len(digits) <= 15:
        return {
            "success": False,
            "message": "Please enter a valid phone number."
        }

    # Simulated availability check for the prototype.
    if random.random() > 0.95:
        return {
            "success": False,
            "message": "Flight is no longer available."
        }

    flight = selected_flight.flight

    booking_reference = "BK" + uuid.uuid4().hex[:12].upper()

    return {
        "success": True,
        "status": "PENDING_PAYMENT",
        "booking_reference": booking_reference,
        "pnr": None,
        "seat_number": None,
        "ticket_number": None,
        "booking_time": None,
        "passenger_name": passenger_name.strip(),
        "passenger_email": passenger_email.strip(),
        "passenger_phone": passenger_phone.strip(),
        "journey_date": request.date,
        "flight": {
            "flight_id": flight.flight_id,
            "airline": flight.airline,
            "origin": flight.origin,
            "destination": flight.destination,
            "departure": flight.departure,
            "arrival": flight.arrival,
            "duration_min": flight.duration_min,
            "price": flight.price,
            "stops": flight.stops,
            "aircraft": flight.aircraft
        },
        "message": "Pending booking created. Complete payment to confirm."
    }


def confirm_booking(
    booking_result: Dict[str, Any],
    payment_result: Dict[str, Any]
) -> Dict[str, Any]:

    if not booking_result.get("success"):
        return booking_result

    if booking_result.get("status") != "PENDING_PAYMENT":
        return booking_result

    if not payment_result.get("success"):
        return booking_result

    if payment_result.get("verified") is not True:
        return booking_result

    if (
        payment_result.get("booking_reference")
        != booking_result.get("booking_reference")
    ):
        return booking_result

    # These identifiers are generated by this demo application,
    # not issued by an airline.
    now = datetime.now()

    booking_result.update({
        "status": "CONFIRMED_DEMO",
        "pnr": generate_pnr(),
        "seat_number": generate_seat(),
        "ticket_number": "DEMO-TKT-" + uuid.uuid4().hex[:10].upper(),
        "booking_time": now.strftime("%Y-%m-%d %H:%M:%S"),
        "payment": {
            "transaction_id": payment_result.get("transaction_id"),
            "payment_method": payment_result.get("payment_method"),
            "amount": payment_result.get("amount"),
            "status": "SUCCESS",
            "verified": True
        },
        "message": "Demo booking confirmed after verified payment."
    })

    return booking_result
