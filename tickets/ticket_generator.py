
import os
import re
from io import BytesIO
from xml.sax.saxutils import escape

import qrcode

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image
)


def safe_text(value):
    """Safely format values for PDF paragraphs."""
    if value is None or str(value).strip() == "":
        return "Not available"

    return escape(str(value))


def generate_qr_code(ticket_number, booking_reference):
    """
    Generate a QR code containing only demo ticket identifiers.
    It does not independently verify an airline reservation.
    """
    qr_content = (
        f"DEMO-TICKET|{ticket_number}|{booking_reference}"
    )

    qr = qrcode.QRCode(
        version=1,
        box_size=6,
        border=3
    )

    qr.add_data(qr_content)
    qr.make(fit=True)

    qr_image = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    image_buffer = BytesIO()
    qr_image.save(image_buffer, format="PNG")
    image_buffer.seek(0)

    return image_buffer


def generate_ticket(booking):
    """
    Generate a PDF demo e-ticket after payment verification
    and successful demo booking confirmation.
    """

    if booking.get("status") != "CONFIRMED_DEMO":
        raise ValueError(
            "A ticket can only be generated for a confirmed demo booking."
        )

    flight = booking.get("flight", {})
    payment = booking.get("payment", {})

    ticket_number = booking.get("ticket_number")
    booking_reference = booking.get("booking_reference")

    if not ticket_number or not booking_reference:
        raise ValueError("Ticket number or booking reference is missing.")

    os.makedirs("generated_tickets", exist_ok=True)

    safe_ticket_number = re.sub(
        r"[^A-Za-z0-9_-]",
        "_",
        str(ticket_number)
    )

    file_path = os.path.join(
        "generated_tickets",
        f"{safe_ticket_number}.pdf"
    )

    document = SimpleDocTemplate(
        file_path,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=15 * mm,
        bottomMargin=15 * mm
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "TicketTitle",
        parent=styles["Title"],
        fontSize=20,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#17365D"),
        spaceAfter=5
    )

    subtitle_style = ParagraphStyle(
        "TicketSubtitle",
        parent=styles["Normal"],
        fontSize=9,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#B22222"),
        spaceAfter=15
    )

    section_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=12,
        textColor=colors.HexColor("#17365D"),
        spaceBefore=10,
        spaceAfter=7
    )

    normal_style = ParagraphStyle(
        "TicketText",
        parent=styles["Normal"],
        fontSize=9,
        leading=14
    )

    story = []

    # Ticket heading
    story.append(
        Paragraph("FLIGHT E-TICKET", title_style)
    )

    story.append(
        Paragraph(
            "DEMO / SIMULATED BOOKING - NOT VALID FOR TRAVEL",
            subtitle_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Booking Reference:</b> "
            f"{safe_text(booking_reference)}",
            normal_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Demo PNR:</b> {safe_text(booking.get('pnr'))}"
            f"&nbsp;&nbsp;&nbsp;"
            f"<b>Ticket No:</b> {safe_text(ticket_number)}",
            normal_style
        )
    )

    story.append(Spacer(1, 12))

    # Passenger information
    story.append(
        Paragraph("PASSENGER DETAILS", section_style)
    )

    passenger_data = [
        ["Passenger Name", safe_text(booking.get("passenger_name"))],
        ["Email", safe_text(booking.get("passenger_email"))],
        ["Phone", safe_text(booking.get("passenger_phone"))],
        ["Seat Number", safe_text(booking.get("seat_number"))]
    ]

    passenger_table = Table(
        passenger_data,
        colWidths=[45 * mm, 115 * mm]
    )

    passenger_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#EAF0F7")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))

    story.append(passenger_table)

    # Flight information
    story.append(
        Paragraph("FLIGHT DETAILS", section_style)
    )

    flight_data = [
        ["Flight Number", safe_text(flight.get("flight_id"))],
        ["Airline", safe_text(flight.get("airline"))],
        ["From", safe_text(flight.get("origin"))],
        ["To", safe_text(flight.get("destination"))],
        ["Journey Date", safe_text(booking.get("journey_date"))],
        ["Departure", safe_text(flight.get("departure"))],
        ["Arrival", safe_text(flight.get("arrival"))],
        ["Duration", f"{safe_text(flight.get('duration_min'))} minutes"],
        ["Stops", safe_text(flight.get("stops"))],
        ["Aircraft", safe_text(flight.get("aircraft"))]
    ]

    flight_table = Table(
        flight_data,
        colWidths=[45 * mm, 115 * mm]
    )

    flight_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#EAF0F7")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 7),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))

    story.append(flight_table)

    # Payment information
    story.append(
        Paragraph("PAYMENT DETAILS", section_style)
    )

    payment_data = [
        ["Amount Paid", f"INR {safe_text(payment.get('amount'))}"],
        ["Payment Status", safe_text(payment.get('status'))],
        ["Payment Method", safe_text(payment.get('payment_method'))],
        ["Transaction ID", safe_text(payment.get('transaction_id'))],
        ["Booking Time", safe_text(booking.get('booking_time'))]
    ]

    payment_table = Table(
        payment_data,
        colWidths=[45 * mm, 115 * mm]
    )

    payment_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#EAF0F7")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 7),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))

    story.append(payment_table)

    # QR code
    story.append(
        Paragraph("DEMO TICKET QR CODE", section_style)
    )

    qr_buffer = generate_qr_code(
        ticket_number,
        booking_reference
    )

    qr_image = Image(
        qr_buffer,
        width=35 * mm,
        height=35 * mm
    )

    qr_table = Table(
        [[
            qr_image,
            Paragraph(
                "This QR code contains the demo ticket number "
                "and booking reference only. It is not an "
                "airline verification code.",
                normal_style
            )
        ]],
        colWidths=[45 * mm, 115 * mm]
    )

    qr_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("PADDING", (0, 0), (-1, -1), 6)
    ]))

    story.append(qr_table)
    story.append(Spacer(1, 15))

    # Important disclaimer
    disclaimer_style = ParagraphStyle(
        "Disclaimer",
        parent=styles["Normal"],
        fontSize=8,
        leading=11,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#B22222")
    )

    story.append(
        Paragraph(
            "<b>IMPORTANT:</b> This document is generated by an "
            "academic flight-booking prototype. The flight details "
            "come from a demonstration dataset. The PNR, seat and "
            "ticket number are application-generated identifiers. "
            "No airline reservation or travel authorization has "
            "been issued.",
            disclaimer_style
        )
    )

    document.build(story)

    return os.path.abspath(file_path)
