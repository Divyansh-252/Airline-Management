"""
billing.py
----------
Generates and saves ticket receipts.
"""

import os
from database import DatabaseManager
from models import Passenger, Flight, Ticket
from utils import (print_header, print_success, print_error,
                   get_int, log_event, press_enter)
from colorama import Fore, Style


TICKET_DIR = os.path.join(os.path.dirname(__file__), "..", "tickets")


class BillingManager:
    """Handles ticket generation and saving."""

    def __init__(self, db):
        self.db = db

    def generate_ticket(self):
        """Generate and save a ticket for a passenger."""
        print_header("GENERATE TICKET / BILL")

        pid = get_int("Enter Passenger ID")
        row = self.db.get_passenger_by_id(pid)

        if not row:
            print_error(f"No passenger found with ID {pid}.")
            press_enter()
            return

        # Create model objects
        passenger = Passenger(
            row["passenger_id"], row["passenger_name"], row["age"],
            row["gender"], row["phone"], row["flight_number"], row["seat_number"]
        )

        flight_row = self.db.get_flight_by_number(passenger.flight_number)
        if not flight_row:
            print_error(f"Flight {passenger.flight_number} not found.")
            press_enter()
            return

        flight = Flight(
            flight_row["flight_id"], flight_row["flight_number"],
            flight_row["airline_name"], flight_row["source"],
            flight_row["destination"], flight_row["date"],
            flight_row["departure_time"], flight_row["arrival_time"],
            flight_row["ticket_price"], flight_row["available_seats"]
        )

        ticket = Ticket(passenger, flight)
        receipt = ticket.get_receipt()

        # Print to screen
        print()
        for line in receipt.splitlines():
            print(Fore.CYAN + "  " + line + Style.RESET_ALL)

        # Save to file
        os.makedirs(TICKET_DIR, exist_ok=True)
        filepath = os.path.join(TICKET_DIR, f"Ticket_{pid:04d}.txt")

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(receipt)

        log_event(f"Ticket generated: PID={pid} saved to {filepath}")
        print_success(f"Ticket saved → {filepath}")
        press_enter()
