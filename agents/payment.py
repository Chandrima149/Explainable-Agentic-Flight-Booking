# import random
# import string
# from datetime import datetime
# from typing import Dict, Any


# def generate_transaction_id(length: int = 12) -> str:
#     """Generate a realistic Transaction / Payment ID"""
#     return "TXN" + ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))


# def payment_agent(
#     amount: float,
#     passenger_name: str,
#     payment_method: str = "UPI"
# ) -> Dict[str, Any]:
#     """
#     Payment Agent
#     - Receives the booking amount
#     - Simulates payment processing
#     - Returns success/failure + Transaction ID
#     """

#     reasoning = []
#     reasoning.append(f"Payment initiated for passenger: {passenger_name}")
#     reasoning.append(f"Amount to be paid: ₹{amount}")
#     reasoning.append(f"Selected payment method: {payment_method}")

#     # Basic validation
#     if amount <= 0:
#         return {
#             "success": False,
#             "message": "Invalid amount.",
#             "transaction_id": None,
#             "reasoning": "Payment failed due to invalid amount."
#         }

#     # Simulate payment success (92% success rate)
#     # is_success = random.random() < 0.92
#     is_success = random.random() < 0.97

#     if not is_success:
#         reasoning.append("Payment gateway returned failure.")
#         return {
#             "success": False,
#             "message": "Payment failed. Please try again.",
#             "transaction_id": None,
#             "reasoning": " | ".join(reasoning)
#         }

#     # Payment successful
#     transaction_id = generate_transaction_id()
#     payment_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#     reasoning.append(f"Payment successful. Transaction ID: {transaction_id}")

#     return {
#         "success": True,
#         "message": "Payment completed successfully!",
#         "transaction_id": transaction_id,
#         "amount": amount,
#         "payment_method": payment_method,
#         "payment_time": payment_time,
#         "reasoning": " | ".join(reasoning)
#     }


import os
import requests
from decimal import Decimal, ROUND_HALF_UP
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://api.razorpay.com/v1"


def amount_to_paise(amount):
    value = Decimal(str(amount)).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    return int(value * 100)


def get_credentials():
    key_id = os.getenv("RAZORPAY_KEY_ID")
    key_secret = os.getenv("RAZORPAY_KEY_SECRET")

    if not key_id or not key_secret:
        raise ValueError("Razorpay credentials are missing from .env")

    if not key_id.startswith("rzp_test_"):
        raise ValueError("Use Razorpay Test Mode credentials only.")

    return key_id, key_secret


def payment_agent(
    amount,
    passenger_name,
    passenger_email,
    passenger_phone,
    booking_reference
):
    """Create a Razorpay Standard Payment Link."""

    try:
        key_id, key_secret = get_credentials()

        paise = amount_to_paise(amount)
        if paise <= 0:
            raise ValueError("Payment amount must be positive.")

        payload = {
            "amount": paise,
            "currency": "INR",
            "accept_partial": False,
            "reference_id": booking_reference,
            "description": f"Flight booking - {booking_reference}",
            "customer": {
                "name": passenger_name,
                "email": passenger_email,
                "contact": passenger_phone
            },
            "notify": {
                "sms": False,
                "email": False
            },
            "reminder_enable": False,
            "notes": {
                "booking_reference": booking_reference
            }
        }

        response = requests.post(
            f"{BASE_URL}/payment_links",
            auth=(key_id, key_secret),
            json=payload,
            timeout=30
        )
        response.raise_for_status()

        data = response.json()

        return {
            "success": True,
            "status": "PENDING",
            "payment_mode": "RAZORPAY_TEST",
            "payment_link_id": data["id"],
            "payment_url": data["short_url"],
            "booking_reference": data["reference_id"],
            "amount": amount,
            "message": "Payment link created successfully."
        }

    except (requests.RequestException, ValueError, KeyError) as error:
        return {
            "success": False,
            "status": "ERROR",
            "message": str(error)
        }


def verify_payment(
    payment_link_id,
    expected_amount,
    expected_booking_reference
):
    """Verify payment directly using Razorpay's API."""

    try:
        key_id, key_secret = get_credentials()

        response = requests.get(
            f"{BASE_URL}/payment_links/{payment_link_id}",
            auth=(key_id, key_secret),
            timeout=30
        )
        response.raise_for_status()

        data = response.json()

        expected_paise = amount_to_paise(expected_amount)

        if data.get("reference_id") != expected_booking_reference:
            return {
                "success": False,
                "verified": False,
                "status": "REVIEW_REQUIRED",
                "message": "Booking reference does not match."
            }

        if data.get("status") != "paid":
            return {
                "success": False,
                "verified": False,
                "status": data.get("status", "PENDING").upper(),
                "message": "Payment has not been completed."
            }

        if data.get("amount_paid") != expected_paise:
            return {
                "success": False,
                "verified": False,
                "status": "REVIEW_REQUIRED",
                "message": "Paid amount does not match booking amount."
            }

        payments = data.get("payments") or []

        captured_payment = next(
            (
                payment for payment in payments
                if payment.get("status") == "captured"
                and payment.get("amount") == expected_paise
            ),
            None
        )

        if not captured_payment:
            return {
                "success": False,
                "verified": False,
                "status": "REVIEW_REQUIRED",
                "message": "Captured payment details could not be verified."
            }

        return {
            "success": True,
            "verified": True,
            "status": "SUCCESS",
            "payment_mode": "RAZORPAY_TEST",
            "transaction_id": captured_payment.get("payment_id"),
            "payment_method": captured_payment.get("method", "Unknown"),
            "amount": expected_amount,
            "booking_reference": expected_booking_reference,
            "message": "Payment verified successfully."
        }

    except (requests.RequestException, ValueError, KeyError) as error:
        return {
            "success": False,
            "verified": False,
            "status": "ERROR",
            "message": str(error)
        }
