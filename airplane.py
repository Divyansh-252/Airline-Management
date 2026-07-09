"""
airplane.py
-----------
Main business logic for managing flights and passengers.
"""

from database import DatabaseManager
from models import Flight, Passenger
from utils import (print_header, print_success, print_error, print_warning,
                   print_info, get_input, get_int, get_float, log_event,
                   is_valid_date, is_valid_time, is_valid_phone,
                   press_enter, print_line)
from colorama import Fore, Style


class Airplane:
    """Handles all flight and passenger operations."""

    AIRLINES = ["Air India", "IndiGo", "SpiceJet", "Vistara", "GoFirst"]

    def __init__(self, db):
        self.db = db

    # ── 1. Add Flight ──

    def add_flight(self):
        """Add a new flight to the system."""
        print_header("ADD NEW FLIGHT")

        flight_number = get_input("Flight Number (e.g. AI101)").upper()
        if not flight_number:
            print_error("Flight number cannot be empty.")
            press_enter()
            return

        # Show airline choices
        print("\n  Airlines:")
        for i, name in enumerate(self.AIRLINES, 1):
            print(f"    {i}. {name}")
        print(f"    {len(self.AIRLINES) + 1}. Other")

        choice = get_int("Select Airline", 1, len(self.AIRLINES) + 1)
        if choice <= len(self.AIRLINES):
            airline_name = self.AIRLINES[choice - 1]
        else:
            airline_name = get_input("Enter Airline Name")

        source = get_input("Source City")
        destination = get_input("Destination City")

        # Get date with validation
        while True:
            flight_date = get_input("Flight Date (YYYY-MM-DD)")
            if is_valid_date(flight_date):
                break
            print_error("Invalid date. Use YYYY-MM-DD format.")

        # Get times with validation
        while True:
            dep_time = get_input("Departure Time (HH:MM)")
            if is_valid_time(dep_time):
                break
            print_error("Invalid time. Use HH:MM format.")

        while True:
            arr_time = get_input("Arrival Time (HH:MM)")
            if is_valid_time(arr_time):
                break
            print_error("Invalid time. Use HH:MM format.")

        ticket_price = get_float("Ticket Price (₹)")
        available_seats = get_int("Available Seats", 1, 500)

        try:
            flight_id = self.db.add_flight(
                flight_number, airline_name, source, destination,
                flight_date, dep_time, arr_time, ticket_price, available_seats
            )
            log_event(f"Flight added: {flight_number} (ID: {flight_id})")
            print_success(f"Flight {flight_number} added! (ID: {flight_id})")
        except Exception as e:
            print_error(f"Error: {e}")

        press_enter()

    # ── 2. View Flights ──

    def view_flights(self):
        """Display all flights in a table."""
        print_header("ALL FLIGHTS")
        flights = self.db.get_all_flights()

        if not flights:
            print_warning("No flights found.")
            press_enter()
            return

        # Print table header
        header = f"{'ID':<5}{'Flight':<9}{'Airline':<13}{'From':<11}{'To':<11}{'Date':<12}{'Dep':<7}{'Arr':<7}{'Price':<10}{'Seats':<6}"
        print(Fore.BLUE + Style.BRIGHT + header + Style.RESET_ALL)
        print_line()

        for f in flights:
            color = Fore.GREEN if f["available_seats"] > 0 else Fore.RED
            row = f"{f['flight_id']:<5}{f['flight_number']:<9}{f['airline_name']:<13}" \
                  f"{f['source']:<11}{f['destination']:<11}{f['date']:<12}" \
                  f"{f['departure_time']:<7}{f['arrival_time']:<7}" \
                  f"₹{f['ticket_price']:<9.2f}{f['available_seats']:<6}"
            print(color + row + Style.RESET_ALL)

        print(f"\n  Total flights: {len(flights)}")
        press_enter()

    # ── 3. Update Flight ──

    def update_flight(self):
        """Update an existing flight's details."""
        print_header("UPDATE FLIGHT")

        flight_id = get_int("Enter Flight ID to update")
        flight = self.db.get_flight_by_id(flight_id)

        if not flight:
            print_error(f"No flight found with ID {flight_id}.")
            press_enter()
            return

        print_info(f"Editing: {flight['flight_number']} | {flight['airline_name']}")
        print("  (Press Enter to keep current value)\n")

        # Get new values (or keep old ones)
        flight_number = get_input(f"Flight Number [{flight['flight_number']}]") or flight['flight_number']
        airline_name = get_input(f"Airline [{flight['airline_name']}]") or flight['airline_name']
        source = get_input(f"Source [{flight['source']}]") or flight['source']
        destination = get_input(f"Destination [{flight['destination']}]") or flight['destination']
        flight_date = get_input(f"Date [{flight['date']}]") or flight['date']
        dep_time = get_input(f"Departure [{flight['departure_time']}]") or flight['departure_time']
        arr_time = get_input(f"Arrival [{flight['arrival_time']}]") or flight['arrival_time']
        price_str = get_input(f"Price [{flight['ticket_price']}]") or str(flight['ticket_price'])
        seats_str = get_input(f"Seats [{flight['available_seats']}]") or str(flight['available_seats'])

        try:
            self.db.update_flight(
                flight_id, flight_number.upper(), airline_name, source, destination,
                flight_date, dep_time, arr_time, float(price_str), int(seats_str)
            )
            log_event(f"Flight updated: ID={flight_id}")
            print_success("Flight updated successfully!")
        except Exception as e:
            print_error(f"Error: {e}")

        press_enter()

    # ── 4. Delete Flight ──

    def delete_flight(self):
        """Delete a flight after confirmation."""
        print_header("DELETE FLIGHT")

        flight_id = get_int("Enter Flight ID to delete")
        flight = self.db.get_flight_by_id(flight_id)

        if not flight:
            print_error(f"No flight found with ID {flight_id}.")
            press_enter()
            return

        # Check for booked passengers
        passengers = self.db.get_passengers_by_flight(flight["flight_number"])
        if passengers:
            print_error(f"Cannot delete — {len(passengers)} passenger(s) booked.")
            press_enter()
            return

        confirm = get_input(f"Delete {flight['flight_number']}? (yes/no)").lower()
        if confirm == "yes":
            self.db.delete_flight(flight_id)
            log_event(f"Flight deleted: {flight['flight_number']}")
            print_success("Flight deleted!")
        else:
            print_warning("Cancelled.")

        press_enter()

    # ── 5. Book Ticket ──

    def book_ticket(self):
        """Book a ticket for a passenger."""
        print_header("BOOK A TICKET")

        # Show available flights
        flights = self.db.get_all_flights()
        available = [f for f in flights if f["available_seats"] > 0]

        if not available:
            print_error("No flights with available seats.")
            press_enter()
            return

        print(Fore.BLUE + Style.BRIGHT +
              f"{'ID':<5}{'Flight':<9}{'Route':<22}{'Date':<12}{'Price':<10}{'Seats':<6}" +
              Style.RESET_ALL)
        print_line()

        for f in available:
            route = f"{f['source']} → {f['destination']}"
            print(f"{f['flight_id']:<5}{f['flight_number']:<9}{route:<22}"
                  f"{f['date']:<12}₹{f['ticket_price']:<9.2f}{f['available_seats']:<6}")

        # Select flight
        flight_id = get_int("\n  Select Flight ID")
        flight = self.db.get_flight_by_id(flight_id)

        if not flight:
            print_error("Invalid Flight ID.")
            press_enter()
            return
        if flight["available_seats"] <= 0:
            print_error("Flight is fully booked.")
            press_enter()
            return

        # Collect passenger details
        name = get_input("Passenger Name")
        age = get_int("Age", 1, 120)
        gender = get_input("Gender (M/F/Other)").upper()
        if gender not in ("M", "F", "OTHER"):
            print_error("Invalid gender.")
            press_enter()
            return

        while True:
            phone = get_input("Phone Number")
            if is_valid_phone(phone):
                break
            print_error("Invalid phone. Enter 7-15 digits.")

        # Auto-assign seat
        booked = self.db.get_passengers_by_flight(flight["flight_number"])
        seat_number = f"S{len(booked) + 1:03d}"

        # Show summary
        print_line()
        print_info(f"Passenger : {name} (Age: {age}, {gender})")
        print_info(f"Flight    : {flight['flight_number']} ({flight['airline_name']})")
        print_info(f"Route     : {flight['source']} → {flight['destination']}")
        print_info(f"Date      : {flight['date']} | Dep: {flight['departure_time']}")
        print_info(f"Seat      : {seat_number}")
        print_info(f"Price     : ₹{flight['ticket_price']:.2f}")
        print_line()

        confirm = get_input("Confirm booking? (yes/no)").lower()
        if confirm != "yes":
            print_warning("Booking cancelled.")
            press_enter()
            return

        # Save booking
        pid = self.db.add_passenger(name, age, gender, phone,
                                    flight["flight_number"], seat_number)
        self.db.update_seats(flight["flight_number"],
                             flight["available_seats"] - 1)

        log_event(f"Ticket booked: {name} on {flight['flight_number']} Seat={seat_number}")
        print_success(f"Booked! Passenger ID: {pid} | Seat: {seat_number}")
        press_enter()

    # ── 6. Cancel Ticket ──

    def cancel_ticket(self):
        """Cancel a booked ticket."""
        print_header("CANCEL TICKET")

        pid = get_int("Enter Passenger ID")
        passenger = self.db.get_passenger_by_id(pid)

        if not passenger:
            print_error(f"No passenger found with ID {pid}.")
            press_enter()
            return

        print_info(f"Name   : {passenger['passenger_name']}")
        print_info(f"Flight : {passenger['flight_number']}")
        print_info(f"Seat   : {passenger['seat_number']}")

        confirm = get_input("Cancel this ticket? (yes/no)").lower()
        if confirm != "yes":
            print_warning("Cancellation aborted.")
            press_enter()
            return

        # Delete passenger and free seat
        flight = self.db.get_flight_by_number(passenger["flight_number"])
        self.db.delete_passenger(pid)

        if flight:
            self.db.update_seats(flight["flight_number"],
                                 flight["available_seats"] + 1)

        log_event(f"Ticket cancelled: PID={pid} {passenger['passenger_name']}")
        print_success("Ticket cancelled! Seat freed.")
        press_enter()

    # ── 7. View Passenger List ──

    def view_passenger_list(self):
        """View all passengers on a specific flight."""
        print_header("PASSENGER LIST")

        flight_num = get_input("Enter Flight Number").upper()
        flight = self.db.get_flight_by_number(flight_num)

        if not flight:
            print_error(f"Flight '{flight_num}' not found.")
            press_enter()
            return

        print_info(f"Flight {flight_num} | {flight['airline_name']} | "
                   f"{flight['source']} → {flight['destination']}")

        passengers = self.db.get_passengers_by_flight(flight_num)
        if not passengers:
            print_warning("No passengers on this flight.")
            press_enter()
            return

        header = f"{'PID':<6}{'Name':<20}{'Age':<6}{'Gender':<8}{'Phone':<15}{'Seat':<6}"
        print(Fore.BLUE + Style.BRIGHT + header + Style.RESET_ALL)
        print_line()

        for p in passengers:
            print(f"{p['passenger_id']:<6}{p['passenger_name']:<20}{p['age']:<6}"
                  f"{p['gender']:<8}{p['phone']:<15}{p['seat_number']:<6}")

        print(f"\n  Total passengers: {len(passengers)}")
        press_enter()

    # ── 9. Dashboard ──

    def show_dashboard(self):
        """Show summary statistics."""
        print_header("DASHBOARD")

        stats = self.db.get_stats()
        print_line()
        print(f"  Total Flights      : {stats['total_flights']}")
        print(f"  Total Passengers   : {stats['total_passengers']}")
        print(f"  Available Seats    : {stats['total_seats']}")
        print(f"  Avg Ticket Price   : ₹{stats['avg_price']:.2f}")
        print_line()
        press_enter()
