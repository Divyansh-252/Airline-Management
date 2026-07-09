"""
database.py
-----------
Handles all SQLite database operations.
Creates tables and provides functions for Flights and Passengers.
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "airplane.db")


class DatabaseManager:
    """Manages all database CRUD operations."""

    def __init__(self):
        self.db_path = DB_PATH
        self._create_tables()

    def _connect(self):
        """Return a new database connection."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _create_tables(self):
        """Create Flights and Passengers tables if they don't exist."""
        conn = self._connect()
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS Flights (
                flight_id       INTEGER PRIMARY KEY AUTOINCREMENT,
                flight_number   TEXT NOT NULL UNIQUE,
                airline_name    TEXT NOT NULL,
                source          TEXT NOT NULL,
                destination     TEXT NOT NULL,
                date            TEXT NOT NULL,
                departure_time  TEXT NOT NULL,
                arrival_time    TEXT NOT NULL,
                ticket_price    REAL NOT NULL,
                available_seats INTEGER NOT NULL DEFAULT 60
            );

            CREATE TABLE IF NOT EXISTS Passengers (
                passenger_id    INTEGER PRIMARY KEY AUTOINCREMENT,
                passenger_name  TEXT NOT NULL,
                age             INTEGER NOT NULL,
                gender          TEXT NOT NULL,
                phone           TEXT NOT NULL,
                flight_number   TEXT NOT NULL,
                seat_number     TEXT NOT NULL
            );
        """)
        conn.commit()
        conn.close()

    # ── Flight Operations ──

    def add_flight(self, flight_number, airline_name, source, destination,
                   date, departure_time, arrival_time, ticket_price, available_seats):
        """Insert a new flight. Returns the new flight ID."""
        conn = self._connect()
        cursor = conn.execute(
            "INSERT INTO Flights (flight_number, airline_name, source, destination, "
            "date, departure_time, arrival_time, ticket_price, available_seats) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (flight_number, airline_name, source, destination, date,
             departure_time, arrival_time, ticket_price, available_seats)
        )
        conn.commit()
        flight_id = cursor.lastrowid
        conn.close()
        return flight_id

    def get_all_flights(self):
        """Return all flights."""
        conn = self._connect()
        rows = conn.execute("SELECT * FROM Flights ORDER BY date").fetchall()
        conn.close()
        return rows

    def get_flight_by_id(self, flight_id):
        """Return a single flight by ID."""
        conn = self._connect()
        row = conn.execute("SELECT * FROM Flights WHERE flight_id=?", (flight_id,)).fetchone()
        conn.close()
        return row

    def get_flight_by_number(self, flight_number):
        """Return a single flight by flight number."""
        conn = self._connect()
        row = conn.execute("SELECT * FROM Flights WHERE flight_number=?", (flight_number,)).fetchone()
        conn.close()
        return row

    def update_flight(self, flight_id, flight_number, airline_name, source,
                      destination, date, departure_time, arrival_time,
                      ticket_price, available_seats):
        """Update a flight's details."""
        conn = self._connect()
        conn.execute(
            "UPDATE Flights SET flight_number=?, airline_name=?, source=?, "
            "destination=?, date=?, departure_time=?, arrival_time=?, "
            "ticket_price=?, available_seats=? WHERE flight_id=?",
            (flight_number, airline_name, source, destination, date,
             departure_time, arrival_time, ticket_price, available_seats, flight_id)
        )
        conn.commit()
        conn.close()

    def delete_flight(self, flight_id):
        """Delete a flight by ID."""
        conn = self._connect()
        conn.execute("DELETE FROM Flights WHERE flight_id=?", (flight_id,))
        conn.commit()
        conn.close()

    def update_seats(self, flight_number, seats):
        """Update available seats for a flight."""
        conn = self._connect()
        conn.execute("UPDATE Flights SET available_seats=? WHERE flight_number=?",
                     (seats, flight_number))
        conn.commit()
        conn.close()

    # ── Passenger Operations ──

    def add_passenger(self, name, age, gender, phone, flight_number, seat_number):
        """Insert a new passenger. Returns the new passenger ID."""
        conn = self._connect()
        cursor = conn.execute(
            "INSERT INTO Passengers (passenger_name, age, gender, phone, "
            "flight_number, seat_number) VALUES (?, ?, ?, ?, ?, ?)",
            (name, age, gender, phone, flight_number, seat_number)
        )
        conn.commit()
        pid = cursor.lastrowid
        conn.close()
        return pid

    def get_passenger_by_id(self, passenger_id):
        """Return a single passenger by ID."""
        conn = self._connect()
        row = conn.execute("SELECT * FROM Passengers WHERE passenger_id=?",
                           (passenger_id,)).fetchone()
        conn.close()
        return row

    def get_passengers_by_flight(self, flight_number):
        """Return all passengers on a given flight."""
        conn = self._connect()
        rows = conn.execute("SELECT * FROM Passengers WHERE flight_number=?",
                            (flight_number,)).fetchall()
        conn.close()
        return rows

    def delete_passenger(self, passenger_id):
        """Delete a passenger by ID."""
        conn = self._connect()
        conn.execute("DELETE FROM Passengers WHERE passenger_id=?", (passenger_id,))
        conn.commit()
        conn.close()

    # ── Statistics ──

    def get_stats(self):
        """Return basic dashboard statistics."""
        conn = self._connect()
        total_flights = conn.execute("SELECT COUNT(*) FROM Flights").fetchone()[0]
        total_passengers = conn.execute("SELECT COUNT(*) FROM Passengers").fetchone()[0]
        total_seats = conn.execute(
            "SELECT COALESCE(SUM(available_seats), 0) FROM Flights"
        ).fetchone()[0]
        avg_price = conn.execute(
            "SELECT COALESCE(AVG(ticket_price), 0) FROM Flights"
        ).fetchone()[0]
        conn.close()

        return {
            "total_flights": total_flights,
            "total_passengers": total_passengers,
            "total_seats": total_seats,
            "avg_price": round(avg_price, 2)
        }
