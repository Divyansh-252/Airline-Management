"""
utils.py
--------
Utility functions used across the Airplane Management System.
Provides colored output, input helpers, and logging.
"""

import os
import re
import logging
from datetime import datetime
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

# ── Logging Setup ──

LOG_FILE = os.path.join(os.path.dirname(__file__), "..", "logs.txt")

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)


def log_event(message):
    """Log an event to logs.txt."""
    logging.info(message)


# ── Colored Print Helpers ──

def print_success(msg):
    print(Fore.GREEN + Style.BRIGHT + "✔  " + msg)

def print_error(msg):
    print(Fore.RED + Style.BRIGHT + "✘  " + msg)

def print_warning(msg):
    print(Fore.YELLOW + Style.BRIGHT + "⚠  " + msg)

def print_info(msg):
    print(Fore.CYAN + Style.BRIGHT + "ℹ  " + msg)

def print_header(title):
    """Print a section header box."""
    border = "═" * 50
    print(Fore.CYAN + Style.BRIGHT)
    print("╔" + border + "╗")
    print("║" + title.center(50) + "║")
    print("╚" + border + "╝")


# ── Input Helpers ──

def get_input(label):
    """Get input from user with colored prompt."""
    return input(Fore.BLUE + Style.BRIGHT + "  " + label + ": " + Style.RESET_ALL).strip()

def get_int(label, min_val=1, max_val=9999):
    """Keep asking until user enters a valid integer in range."""
    while True:
        try:
            val = int(get_input(label))
            if val < min_val or val > max_val:
                print_error(f"Enter a number between {min_val} and {max_val}.")
            else:
                return val
        except ValueError:
            print_error("Please enter a valid number.")

def get_float(label, min_val=0.01):
    """Keep asking until user enters a valid float."""
    while True:
        try:
            val = float(get_input(label))
            if val < min_val:
                print_error(f"Value must be at least {min_val}.")
            else:
                return val
        except ValueError:
            print_error("Please enter a valid number.")


# ── Validators ──

def is_valid_date(date_str):
    """Check if string is a valid YYYY-MM-DD date."""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def is_valid_time(time_str):
    """Check if string is a valid HH:MM time."""
    try:
        datetime.strptime(time_str, "%H:%M")
        return True
    except ValueError:
        return False

def is_valid_phone(phone):
    """Check if phone has 7-15 digits."""
    return bool(re.fullmatch(r"\+?\d{7,15}", phone))


# ── Display Helpers ──

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def press_enter():
    input(Style.DIM + "\n  Press Enter to continue..." + Style.RESET_ALL)

def print_line(char="─", width=50):
    print(Style.DIM + char * width + Style.RESET_ALL)


# ── Website Launcher ──

def open_website():
    """Open the SkyWay website (index.html) in the user's default browser."""
    import webbrowser

    website_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "index.html")
    )

    if not os.path.exists(website_path):
        print_error(f"Website file not found at: {website_path}")
        return

    webbrowser.open(f"file://{website_path}")
    print_success("Opening SkyWay website in your default browser...")
    log_event("Website opened from main menu.")
