"""
main.py
-------
Entry point for the Airplane Management System.
Runs the main menu loop.
"""

import sys
from colorama import Fore, Style

from database import DatabaseManager
from airplane import Airplane
from billing import BillingManager
from utils import clear_screen, press_enter, log_event, open_website


def print_banner():
    """Display the application banner."""
    clear_screen()
    print(Fore.CYAN + Style.BRIGHT + """
  ╔══════════════════════════════════════════════╗
  ║                                              ║
  ║     ✈️  AIRPLANE MANAGEMENT SYSTEM  ✈️       ║
  ║            SkyWay Airlines                   ║
  ║                                              ║
  ╚══════════════════════════════════════════════╝
""" + Style.RESET_ALL)


def print_menu():
    """Print the main menu."""
    print(Fore.MAGENTA + Style.BRIGHT +
          "  ╔══════════════════════════════════╗")
    print("  ║         MAIN MENU                ║")
    print("  ╠══════════════════════════════════╣" + Style.RESET_ALL)

    print(Fore.BLUE + Style.BRIGHT + "    ── Flight Management ──" + Style.RESET_ALL)
    print("    1.  Add Flight")
    print("    2.  View All Flights")
    print("    3.  Update Flight Details")
    print("    4.  Delete Flight")

    print(Fore.BLUE + Style.BRIGHT + "    ── Ticket Booking ──" + Style.RESET_ALL)
    print("    5.  Book Ticket")
    print("    6.  Cancel Ticket")
    print("    7.  View Passenger List")

    print(Fore.BLUE + Style.BRIGHT + "    ── Billing & Reports ──" + Style.RESET_ALL)
    print("    8.  Generate Ticket / Bill")
    print("    9.  Dashboard Statistics")

    print(Fore.BLUE + Style.BRIGHT + "    ── System ──" + Style.RESET_ALL)
    print("   10.  Open Website 🌐")
    print("   11.  " + Fore.RED + "Exit" + Style.RESET_ALL)

    print(Fore.MAGENTA + Style.BRIGHT +
          "  ╚══════════════════════════════════╝" + Style.RESET_ALL)


def main():
    """Main function — runs the menu loop."""
    print_banner()

    # Initialize
    db = DatabaseManager()
    airplane = Airplane(db)
    billing = BillingManager(db)

    log_event("System started.")

    while True:
        print_banner()
        print_menu()

        try:
            choice = int(input(Fore.BLUE + Style.BRIGHT +
                               "\n  Enter choice (1-11): " + Style.RESET_ALL))
        except ValueError:
            print(Fore.RED + "  Invalid input. Enter a number." + Style.RESET_ALL)
            press_enter()
            continue

        if choice == 1:
            airplane.add_flight()
        elif choice == 2:
            airplane.view_flights()
        elif choice == 3:
            airplane.update_flight()
        elif choice == 4:
            airplane.delete_flight()
        elif choice == 5:
            airplane.book_ticket()
        elif choice == 6:
            airplane.cancel_ticket()
        elif choice == 7:
            airplane.view_passenger_list()
        elif choice == 8:
            billing.generate_ticket()
        elif choice == 9:
            airplane.show_dashboard()
        elif choice == 10:
            open_website()
            press_enter()
        elif choice == 11:
            log_event("System exited.")
            print(Fore.GREEN + Style.BRIGHT + "\n  Thank you! Goodbye. ✈️\n" + Style.RESET_ALL)
            break
        else:
            print(Fore.RED + "  Invalid choice. Enter 1-11." + Style.RESET_ALL)
            press_enter()


if __name__ == "__main__":
    main()
