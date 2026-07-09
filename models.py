"""
models.py
---------
Simple OOP classes for Flight, Passenger, and Ticket.
These hold data — the database handles storage separately.
"""

from datetime import datetime


class Flight:
    """Represents an airplane flight."""

    def __init__(self, flight_id, flight_number, airline_name, source,
                 destination, date, departure_time, arrival_time,
                 ticket_price, available_seats):
        self.flight_id = flight_id
        self.flight_number = flight_number
        self.airline_name = airline_name
        self.source = source
        self.destination = destination
        self.date = date
        self.departure_time = departure_time
        self.arrival_time = arrival_time
        self.ticket_price = ticket_price
        self.available_seats = available_seats

    def __str__(self):
        return (f"Flight {self.flight_number} | {self.airline_name} | "
                f"{self.source} → {self.destination} | ₹{self.ticket_price}")


class Passenger:
    """Represents a passenger with a booked ticket."""

    def __init__(self, passenger_id, passenger_name, age, gender,
                 phone, flight_number, seat_number):
        self.passenger_id = passenger_id
        self.passenger_name = passenger_name
        self.age = age
        self.gender = gender
        self.phone = phone
        self.flight_number = flight_number
        self.seat_number = seat_number

    def __str__(self):
        return f"Passenger {self.passenger_name} | Seat {self.seat_number}"


class Ticket:
    """Holds billing details for a passenger's ticket."""

    TAX_RATE = 0.05  # 5% tax

    def __init__(self, passenger, flight):
        self.passenger = passenger
        self.flight = flight
        self.base_price = flight.ticket_price
        self.tax = round(self.base_price * self.TAX_RATE, 2)
        self.total = round(self.base_price + self.tax, 2)

    def get_receipt(self):
        """Return a formatted ticket receipt as a string."""
        p = self.passenger
        f = self.flight
        line = "=" * 48

        receipt = f"""
{line}
         SKYWAY AIRLINES
       TICKET / RECEIPT
{line}
 Ticket No    : TKT-{p.passenger_id:04d}
 Date Issued  : {datetime.now().strftime('%Y-%m-%d %H:%M')}
{'-' * 48}
 PASSENGER
 Name         : {p.passenger_name}
 Age          : {p.age}
 Gender       : {p.gender}
 Phone        : {p.phone}
 Seat         : {p.seat_number}
{'-' * 48}
 FLIGHT
 Flight No    : {f.flight_number}
 Airline      : {f.airline_name}
 Route        : {f.source} → {f.destination}
 Date         : {f.date}
 Departure    : {f.departure_time}
 Arrival      : {f.arrival_time}
{'-' * 48}
 BILLING
 Base Price   : ₹{self.base_price:>10.2f}
 Tax (5%)     : ₹{self.tax:>10.2f}
 TOTAL        : ₹{self.total:>10.2f}
{line}
    Thank you for flying with SkyWay Airlines!
{line}
"""
        return receipt.strip()
