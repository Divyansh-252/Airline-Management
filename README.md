# ✈️ Airplane Management System

A simple, menu-driven Airplane Management System built in Python using OOP and SQLite.

## Features

1. Add Flight
2. View All Flights
3. Update Flight Details
4. Delete Flight
5. Book Ticket
6. Cancel Ticket
7. View Passenger List
8. Generate Ticket / Bill
9. Dashboard Statistics
10. Exit

## Project Structure

```
airplane_management/
├── main.py          # Entry point — menu loop
├── airplane.py      # Business logic (flights, booking)
├── database.py      # SQLite CRUD operations
├── models.py        # OOP classes (Flight, Passenger, Ticket)
├── billing.py       # Ticket/receipt generation
├── utils.py         # Input helpers, validators, colored output
├── requirements.txt # Dependencies
└── README.md        # This file
```

## Database Tables

**Flights** — flight_id, flight_number, airline_name, source, destination, date, departure_time, arrival_time, ticket_price, available_seats

**Passengers** — passenger_id, passenger_name, age, gender, phone, flight_number, seat_number

## How to Run

```bash
cd airplane_management
pip install -r requirements.txt
python main.py
```

## Technologies Used

- Python 3
- SQLite (built-in)
- Colorama (colored terminal output)
- OOP, File Handling, Exception Handling
