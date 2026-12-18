# # from core.workflow import run_booking_workflow
# # import json

# # def print_result(result):
# #     print("\n" + "="*60)
# #     print("FLIGHT BOOKING RESULT")
# #     print("="*60)

# #     print(f"\nUser Request: {result.request.raw_text}")
# #     print(f"Success: {result.success}")
# #     print(f"Response Time: {result.response_time_sec} seconds")

# #     print("\n--- Extracted Preferences ---")
# #     print(f"Origin       : {result.request.origin}")
# #     print(f"Destination  : {result.request.destination}")
# #     print(f"Budget       : {result.request.budget}")
# #     print(f"Max Stops    : {result.request.max_stops}")
# #     print(f"Max Duration : {result.request.max_duration_min}")

# #     print("\n--- Top Recommended Flights ---")
# #     if not result.ranked_flights:
# #         print("No flights found.")
# #     else:
# #         for r in result.ranked_flights:
# #             f = r.flight
# #             print(f"{r.rank}. {f.flight_id} | {f.airline:12} | ₹{f.price:7.0f} | {f.duration_min:3} min | {f.stops} stops | Score: {r.score:.3f}")

# #     print("\n--- Constraint Report ---")
# #     print(json.dumps(result.constraint_report, indent=2))

# #     print("\n--- Agent Reasoning Traces ---")
# #     for t in result.agent_traces:
# #         print(f"\n[{t.agent_name}]")
# #         print(t.reasoning)

# #     print("\n--- Final Explanation ---")
# #     print(result.explanation)
# #     print("\n" + "="*60)

# # if __name__ == "__main__":
# #     print("Explainable Agentic Flight Booking System")
# #     print("Type your flight request (or 'quit' to exit)\n")

# #     while True:
# #         user_input = input("You: ").strip()
# #         if user_input.lower() in ["quit", "exit", "q"]:
# #             break
# #         if not user_input:
# #             continue

# #         result = run_booking_workflow(user_input)
# #         print_result(result)



# # from core.workflow import run_booking_workflow
# # from agents.booking import booking_agent
# # import json


# # def print_result(result):
# #     print("\n" + "="*60)
# #     print("FLIGHT BOOKING RESULT")
# #     print("="*60)
# #     print(f"User Request     : {result.request.raw_text if hasattr(result.request, 'raw_text') else 'N/A'}")
# #     print(f"Success          : {result.success}")
# #     print(f"Response Time    : {result.response_time_sec} seconds")

# #     print("\n--- Extracted Preferences ---")
# #     print(f"Origin       : {result.request.origin}")
# #     print(f"Destination  : {result.request.destination}")
# #     print(f"Budget       : {result.request.budget}")
# #     print(f"Max Stops    : {result.request.max_stops}")

# #     print("\n--- Top Recommended Flights ---")
# #     if not result.ranked_flights:
# #         print("No flights found.")
# #     else:
# #         for i, rf in enumerate(result.ranked_flights, 1):
# #             f = rf.flight
# #             print(f"{i}. {f.flight_id:8} | {f.airline:12} | ₹{f.price:7.0f} | {f.duration_min:4} min | {f.stops} stops | Score: {rf.score:.3f}")

# #     print("\n--- Final Explanation ---")
# #     print(result.explanation)
# #     print("="*60)


# # def main():
# #     print("Explainable Agentic Flight Booking System")
# #     print("Type your flight request (or 'quit' to exit)\n")

# #     while True:
# #         user_input = input("You: ").strip()
# #         if user_input.lower() in ["quit", "exit", "q"]:
# #             print("Goodbye!")
# #             break

# #         if not user_input:
# #             continue

# #         # Run the main agentic workflow
# #         result = run_booking_workflow(user_input)
# #         print_result(result)

# #         # Ask if user wants to book
# #         if result.success and result.selected_flight:
# #             choice = input("\nDo you want to book the top recommended flight? (yes/no): ").strip().lower()

# #             if choice in ["yes", "y"]:
# #                 print("\nPlease provide passenger details:")
# #                 name = input("Passenger Name: ").strip() or "Passenger"
# #                 email = input("Email: ").strip() or "passenger@example.com"
# #                 phone = input("Phone: ").strip() or "9999999999"

# #                 # Call Booking Agent
# #                 booking_result = booking_agent(
# #                     selected_flight=result.selected_flight,
# #                     request=result.request,
# #                     passenger_name=name,
# #                     passenger_email=email,
# #                     passenger_phone=phone
# #                 )

# #                 print("\n" + "="*60)
# #                 print("BOOKING RESULT")
# #                 print("="*60)

# #                 if booking_result["success"]:
# #                     print("Status          : CONFIRMED")
# #                     print(f"PNR             : {booking_result['pnr']}")
# #                     print(f"Passenger       : {booking_result['passenger_name']}")
# #                     print(f"Flight          : {booking_result['flight']['flight_id']} ({booking_result['flight']['airline']})")
# #                     print(f"Route           : {booking_result['flight']['origin']} → {booking_result['flight']['destination']}")
# #                     print(f"Price           : ₹{booking_result['flight']['price']}")
# #                     print(f"Booking Time    : {booking_result['booking_time']}")
# #                 else:
# #                     print("Status          : FAILED")
# #                     print(f"Message         : {booking_result['message']}")

# #                 print("\n--- Booking Agent Reasoning ---")
# #                 print(booking_result["reasoning"])
# #                 print("="*60)


# # if __name__ == "__main__":
# #     main()


# from core.workflow import run_booking_workflow
# from agents.booking import booking_agent
# from agents.payment import payment_agent


# def print_result(result):
#     print("\n" + "="*60)
#     print("FLIGHT BOOKING RESULT")
#     print("="*60)
#     print(f"Success          : {result.success}")
#     print(f"Response Time    : {result.response_time_sec} seconds")

#     print("\n--- Extracted Preferences ---")
#     print(f"Origin       : {result.request.origin}")
#     print(f"Destination  : {result.request.destination}")
#     print(f"Budget       : {result.request.budget}")
#     print(f"Max Stops    : {result.request.max_stops}")

#     print("\n--- Top Recommended Flights ---")
#     if not result.ranked_flights:
#         print("No flights found.")
#     else:
#         for i, rf in enumerate(result.ranked_flights, 1):
#             f = rf.flight
#             print(f"{i}. {f.flight_id:8} | {f.airline:12} | ₹{f.price:7.0f} | {f.duration_min:4} min | {f.stops} stops | Score: {rf.score:.3f}")

#     print("\n--- Final Explanation ---")
#     print(result.explanation)
#     print("="*60)


# def main():
#     print("Explainable Agentic Flight Booking System")
#     print("Type your flight request (or 'quit' to exit)\n")

#     while True:
#         user_input = input("You: ").strip()
#         if user_input.lower() in ["quit", "exit", "q"]:
#             print("Goodbye!")
#             break

#         if not user_input:
#             continue

#         # 1. Run main agentic workflow
#         result = run_booking_workflow(user_input)
#         print_result(result)

#         if not (result.success and result.selected_flight):
#             continue

#         # 2. Ask for booking
#         choice = input("\nDo you want to book the top recommended flight? (yes/no): ").strip().lower()
#         if choice not in ["yes", "y"]:
#             continue

#         print("\nPlease provide passenger details:")
#         name = input("Passenger Name: ").strip() or "Passenger"
#         email = input("Email: ").strip() or "passenger@example.com"
#         phone = input("Phone: ").strip() or "9999999999"

#         # 3. Call Booking Agent
#         booking_result = booking_agent(
#             selected_flight=result.selected_flight,
#             request=result.request,
#             passenger_name=name,
#             passenger_email=email,
#             passenger_phone=phone
#         )

#         print("\n" + "="*60)
#         print("BOOKING RESULT")
#         print("="*60)

#         if not booking_result["success"]:
#             print("Status          : FAILED")
#             print(f"Message         : {booking_result['message']}")
#             print("\n--- Booking Agent Reasoning ---")
#             print(booking_result["reasoning"])
#             print("="*60)
#             continue

#         # Booking successful
#         print("Status          : CONFIRMED")
#         print(f"PNR             : {booking_result['pnr']}")
#         print(f"Passenger       : {booking_result['passenger_name']}")
#         print(f"Flight          : {booking_result['flight']['flight_id']} ({booking_result['flight']['airline']})")
#         print(f"Route           : {booking_result['flight']['origin']} → {booking_result['flight']['destination']}")
#         print(f"Price           : ₹{booking_result['flight']['price']}")
#         print(f"Booking Time    : {booking_result['booking_time']}")
#         print("\n--- Booking Agent Reasoning ---")
#         print(booking_result["reasoning"])
#         print("="*60)

#         # 4. Ask for Payment
#         pay_choice = input("\nDo you want to proceed with payment? (yes/no): ").strip().lower()
#         if pay_choice not in ["yes", "y"]:
#             print("Payment cancelled.")
#             continue

#         print("\nSelect Payment Method:")
#         print("1. UPI")
#         print("2. Credit/Debit Card")
#         print("3. Net Banking")
#         method_choice = input("Enter choice (1/2/3): ").strip()

#         method_map = {
#             "1": "UPI",
#             "2": "Credit/Debit Card",
#             "3": "Net Banking"
#         }
#         payment_method = method_map.get(method_choice, "UPI")

#         # 5. Call Payment Agent
#         payment_result = payment_agent(
#             amount=booking_result["flight"]["price"],
#             passenger_name=name,
#             payment_method=payment_method
#         )

#         print("\n" + "="*60)
#         print("PAYMENT RESULT")
#         print("="*60)

#         if payment_result["success"]:
#             print("Status            : SUCCESS")
#             print(f"Transaction ID    : {payment_result['transaction_id']}")
#             print(f"Amount Paid       : ₹{payment_result['amount']}")
#             print(f"Payment Method    : {payment_result['payment_method']}")
#             print(f"Payment Time      : {payment_result['payment_time']}")
#             print("\nBooking + Payment completed successfully!")
#         else:
#             print("Status            : FAILED")
#             print(f"Message           : {payment_result['message']}")

#         print("\n--- Payment Agent Reasoning ---")
#         print(payment_result["reasoning"])
#         print("="*60)


# if __name__ == "__main__":
#     main()




import re
import time
import webbrowser
from pathlib import Path

from core.workflow import run_booking_workflow
from agents.booking import booking_agent, confirm_booking
from agents.payment import payment_agent, verify_payment
from tickets.ticket_generator import generate_ticket


# ============================================================
# 1. DISPLAY FLIGHT SEARCH RESULTS
# ============================================================

def print_result(result):

    print("\n" + "=" * 65)
    print("FLIGHT BOOKING RESULT")
    print("=" * 65)

    print(f"User Request      : {result.request.raw_text}")
    print(f"Success           : {result.success}")
    print(f"Response Time     : {result.response_time_sec} seconds")

    print("\n--- Extracted Preferences ---")

    print(f"Origin            : {result.request.origin}")
    print(f"Destination       : {result.request.destination}")
    print(f"Journey Date      : {result.request.date}")
    print(f"Budget            : {result.request.budget}")
    print(f"Max Stops         : {result.request.max_stops}")

    print("\n--- Top Recommended Flights ---")

    if not result.ranked_flights:
        print("No flights found.")

    else:
        for i, rf in enumerate(result.ranked_flights, 1):

            flight = rf.flight

            print(
                f"{i}. {flight.flight_id:8} | "
                f"{flight.airline:12} | "
                f"Rs.{flight.price:7.0f} | "
                f"{flight.duration_min:4} min | "
                f"{flight.stops} stops | "
                f"Score: {rf.score:.3f}"
            )

    print("\n--- Final Explanation ---")
    print(result.explanation)

    print("=" * 65)


# ============================================================
# 2. YES / NO INPUT VALIDATION
# ============================================================

def ask_yes_no(message):

    while True:

        answer = input(message).strip().lower()

        if answer in ["yes", "y"]:
            return True

        elif answer in ["no", "n"]:
            return False

        else:
            print("Please enter yes or no.")


# ============================================================
# 3. PASSENGER DETAILS VALIDATION
# ============================================================

def collect_passenger_details():

    print("\nPlease provide passenger details.")

    # Passenger name validation
    while True:

        name = input("Passenger Name: ").strip()

        if len(name) >= 3 and re.search(r"[A-Za-z]", name):
            break

        print("Invalid name. Please enter a valid name.")

    # Email validation
    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    while True:

        email = input("Email: ").strip()

        if re.fullmatch(email_pattern, email):
            break

        print("Invalid email address. Please try again.")

    # Phone validation
    while True:

        phone = input(
            "Phone (with country code if applicable): "
        ).strip()

        digits = re.sub(r"\D", "", phone)

        if 10 <= len(digits) <= 15:
            break

        print(
            "Invalid phone number. Enter 10 to 15 digits, "
            "including country code if applicable."
        )

    return name, email, phone


# ============================================================
# 4. ROUTE VALIDATION
# ============================================================

def route_is_valid(result):

    origin = result.request.origin
    destination = result.request.destination

    if not origin or not destination:

        print("\nROUTE EXTRACTION FAILED")

        print(
            "The system could not identify both origin and "
            "destination."
        )

        print(
            "Please enter a clearer request, for example: "
            "Cheapest flight from CCU to DEL."
        )

        return False

    selected_flight = result.selected_flight.flight

    if (
        selected_flight.origin.strip().upper()
        != origin.strip().upper()

        or

        selected_flight.destination.strip().upper()
        != destination.strip().upper()
    ):

        print("\nROUTE VALIDATION FAILED")

        print(f"Requested route : {origin} -> {destination}")

        print(
            f"Selected route  : {selected_flight.origin} "
            f"-> {selected_flight.destination}"
        )

        print("Booking has been stopped.")

        return False

    return True


# ============================================================
# 5. MAIN APPLICATION
# ============================================================

def main():

    print("=" * 65)
    print("EXPLAINABLE AGENTIC FLIGHT BOOKING SYSTEM")
    print("=" * 65)

    print("Type your flight request (or 'quit' to exit)\n")

    while True:

        # ----------------------------------------------------
        # STEP 1: GET USER FLIGHT REQUEST
        # ----------------------------------------------------

        user_input = input("You: ").strip()

        if user_input.lower() in ["quit", "exit", "q"]:

            print("Goodbye!")
            break

        if not user_input:
            continue

        # ----------------------------------------------------
        # STEP 2: RUN AGENTIC FLIGHT WORKFLOW
        # ----------------------------------------------------

        try:

            result = run_booking_workflow(user_input)

        except Exception as error:

            print("\nWorkflow error:", error)
            print("Please try again.")

            continue

        print_result(result)

        if not result.success or not result.selected_flight:

            print("\nNo valid flight recommendation available.")
            continue

        # ----------------------------------------------------
        # STEP 3: VALIDATE ROUTE
        # ----------------------------------------------------

        if not route_is_valid(result):
            continue

        # ----------------------------------------------------
        # STEP 4: ASK FOR BOOKING CONFIRMATION
        # ----------------------------------------------------

        choice = ask_yes_no(
            "\nDo you want to book the top recommended flight? "
            "(yes/no): "
        )

        if not choice:
            continue

        # ----------------------------------------------------
        # STEP 5: COLLECT PASSENGER DETAILS
        # ----------------------------------------------------

        name, email, phone = collect_passenger_details()

        # ----------------------------------------------------
        # STEP 6: CREATE PENDING BOOKING
        # ----------------------------------------------------

        try:

            booking = booking_agent(
                selected_flight=result.selected_flight,
                request=result.request,
                passenger_name=name,
                passenger_email=email,
                passenger_phone=phone
            )

        except Exception as error:

            print("\nBooking creation error:", error)
            continue

        if not booking.get("success"):

            print("\nBooking could not be created:")

            print(
                booking.get(
                    "message",
                    "Unknown booking error."
                )
            )

            continue

        print("\n" + "=" * 65)
        print("PENDING BOOKING CREATED")
        print("=" * 65)

        print(f"Booking Reference : {booking['booking_reference']}")
        print(f"Passenger         : {booking['passenger_name']}")
        print(f"Flight            : {booking['flight']['flight_id']}")

        print(
            f"Route             : {booking['flight']['origin']} "
            f"-> {booking['flight']['destination']}"
        )

        print(f"Amount            : Rs.{booking['flight']['price']}")
        print("Status            : PENDING PAYMENT")

        print("=" * 65)

        # ----------------------------------------------------
        # STEP 7: ASK FOR PAYMENT
        # ----------------------------------------------------

        pay_choice = ask_yes_no(
            "\nProceed to Razorpay Test Payment? (yes/no): "
        )

        if not pay_choice:

            print("Booking remains pending.")
            print("No ticket has been generated.")

            continue

        # ----------------------------------------------------
        # STEP 8: CREATE RAZORPAY PAYMENT LINK
        # ----------------------------------------------------

        try:

            payment = payment_agent(
                amount=booking["flight"]["price"],
                passenger_name=booking["passenger_name"],
                passenger_email=booking["passenger_email"],
                passenger_phone=booking["passenger_phone"],
                booking_reference=booking["booking_reference"]
            )

        except Exception as error:

            print("\nPayment link creation error:", error)
            continue

        if not payment.get("success"):

            print("\nCould not create payment link:")

            print(
                payment.get(
                    "message",
                    "Unknown payment error."
                )
            )

            continue

        print("\n" + "=" * 65)
        print("RAZORPAY PAYMENT LINK CREATED")
        print("=" * 65)

        print(f"Payment Link ID : {payment['payment_link_id']}")
        print(f"Payment URL     : {payment['payment_url']}")
        print("Payment Mode    : TEST MODE")

        print("=" * 65)

        # ----------------------------------------------------
        # STEP 9: OPEN PAYMENT CHECKOUT
        # ----------------------------------------------------

        try:

            webbrowser.open(payment["payment_url"])

        except Exception:

            print("Could not open browser automatically.")
            print("Please open the payment URL manually.")

        print("\nComplete the payment in your browser.")

        input(
            "After completing checkout, return here and press Enter..."
        )

        # ----------------------------------------------------
        # STEP 10: VERIFY PAYMENT
        # ----------------------------------------------------

        print("\nChecking payment status...")

        verified_payment = None

        for attempt in range(12):

            try:

                verified_payment = verify_payment(
                    payment_link_id=payment["payment_link_id"],
                    expected_amount=booking["flight"]["price"],
                    expected_booking_reference=booking["booking_reference"]
                )

            except Exception as error:

                print("\nPayment verification error:", error)
                break

            if verified_payment.get("success"):
                break

            status = verified_payment.get(
                "status",
                "UNKNOWN"
            )

            if status in [
                "CANCELLED",
                "EXPIRED",
                "REVIEW_REQUIRED",
                "ERROR"
            ]:

                break

            if attempt < 11:

                print(
                    f"Payment status: {status}. "
                    "Checking again in 5 seconds..."
                )

                time.sleep(5)

        # ----------------------------------------------------
        # STEP 11: CHECK PAYMENT RESULT
        # ----------------------------------------------------

        if (
            not verified_payment
            or not verified_payment.get("success")
        ):

            print("\nPAYMENT NOT VERIFIED")

            if verified_payment:

                print(
                    verified_payment.get(
                        "message",
                        "Payment has not been completed or verified."
                    )
                )

            print("Booking remains pending.")
            print("No PNR or ticket has been generated.")

            continue

        print("\nPayment successfully verified with Razorpay.")

        # ----------------------------------------------------
        # STEP 12: CONFIRM DEMO BOOKING
        # ----------------------------------------------------

        try:

            confirmed_booking = confirm_booking(
                booking_result=booking,
                payment_result=verified_payment
            )

        except Exception as error:

            print("\nBooking confirmation error:", error)

            print(
                "Payment was verified, but booking confirmation failed."
            )

            print(
                "Please investigate before attempting another payment."
            )

            continue

        if confirmed_booking.get("status") != "CONFIRMED_DEMO":

            print("\nBooking confirmation failed.")

            print(
                "Please review the payment and booking information."
            )

            continue

        # ----------------------------------------------------
        # STEP 13: GENERATE PDF E-TICKET
        # ----------------------------------------------------

        try:

            ticket_path = generate_ticket(confirmed_booking)

            print("\n" + "=" * 65)
            print("PDF E-TICKET GENERATED SUCCESSFULLY")
            print("=" * 65)

            print(f"Ticket Number : {confirmed_booking['ticket_number']}")
            print(f"PDF Location  : {ticket_path}")

            # Automatically open generated PDF
            webbrowser.open(
                Path(ticket_path).resolve().as_uri()
            )

        except Exception as error:

            print("\nTicket generation failed:")
            print(error)

            print(
                "The booking was confirmed, but the PDF could not "
                "be generated."
            )

        # ----------------------------------------------------
        # STEP 14: DISPLAY FINAL BOOKING DETAILS
        # ----------------------------------------------------

        print("\n" + "=" * 65)
        print("DEMO BOOKING CONFIRMED")
        print("=" * 65)

        print(f"PNR               : {confirmed_booking['pnr']}")
        print(f"Seat              : {confirmed_booking['seat_number']}")

        print(
            f"Ticket Number     : "
            f"{confirmed_booking['ticket_number']}"
        )

        print(
            f"Booking Reference : "
            f"{confirmed_booking['booking_reference']}"
        )

        print(
            f"Transaction ID    : "
            f"{verified_payment['transaction_id']}"
        )

        print(
            f"Payment Method    : "
            f"{verified_payment['payment_method']}"
        )

        print(
            f"Amount Paid       : "
            f"Rs.{verified_payment['amount']}"
        )

        print(
            f"Booking Time      : "
            f"{confirmed_booking['booking_time']}"
        )

        print("\nPayment verified successfully.")
        print("Demo booking confirmed.")
        print("Your PDF ticket has been generated.")

        print("=" * 65)


# ============================================================
# 6. APPLICATION ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()
