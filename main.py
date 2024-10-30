"""
Python Slot Machine - A beginner project to learn Python fundamentals.
This program simulates a slot machine game where users can deposit money,
place bets, and spin to win based on matching symbols.
"""

# Import the random module for generating random slot machine results
import random

# Game configuration constants
# Maximum number of lines a user can bet on
MAX_LINES = 3

# Maximum bet amount per line
MAX_BET = 100

# Minimum bet amount per line
MIN_BET = 1

# Number of rows in the slot machine
ROWS = 3

# Number of columns in the slot machine
COLS = 3

# Symbol configuration - how many of each symbol appear on the reels
# More rare symbols (A) have lower count, common symbols (D) have higher count
symbol_count = {
    "A": 2,  # Rare - highest value
    "B": 4,  # Uncommon
    "C": 6,  # Common
    "D": 8   # Most common - lowest value
}

# The payout value for each symbol when you get a winning line
symbol_value = {
    "A": 5,  # Best symbol - 5x bet
    "B": 4,  # Second best - 4x bet
    "C": 3,  # Third - 3x bet
    "D": 2   # Lowest - 2x bet
}


def deposit():
    """
    Function to handle user deposit.
    Keeps asking until user enters a valid positive number.
    """
    while True:
        amount = input("What would you like to deposit? $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("Amount must be greater than 0.")
        else:
            print("Please enter a number.")

    print(f"You have deposited ${amount}")
    return amount


def get_number_of_lines():
    """
    Ask user how many lines they want to bet on.
    Returns the number of lines (1-3).
    """
    while True:
        lines = input(
            f"Enter the number of lines to bet on (1-{MAX_LINES})? ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                break
            else:
                print("Enter a valid number of lines.")
        else:
            print("Please enter a number.")

    return lines


def get_bet():
    """
    Ask user how much they want to bet per line.
    Validates that bet is between MIN_BET and MAX_BET.
    """
    while True:
        amount = input("What would you like to bet on each line? $")
        if amount.isdigit():
            amount = int(amount)
            if MIN_BET <= amount <= MAX_BET:
                break
            else:
                print(f"Amount must be between ${MIN_BET} - ${MAX_BET}.")
        else:
            print("Please enter a number.")

    print(f"You placed a bet of ${amount}")
    return amount


def get_slot_machine_spin(rows, cols, symbols):
    """
    Generate a random spin of the slot machine.
    Creates a 2D list representing the slot machine display.
    """
    all_symbols = []
    for symbol, symbol_count in symbols.items():
        for _ in range(symbol_count):
            all_symbols.append(symbol)

    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)

    return columns


def print_slot_machine(columns):
    """
    Print the slot machine display in a nice formatted way.
    """
    print("\n" + "="*20)
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row], end=" | ")
            else:
                print(column[row], end="")
        print()
    print("="*20 + "\n")


def show_paytable():
    """
    Display the paytable showing symbol values.
    """
    print("\n" + "="*30)
    print("         PAYTABLE")
    print("="*30)
    for symbol, value in symbol_value.items():
        print(f"  {symbol} : ${value}x bet")
    print("="*30 + "\n")


def check_winnings(columns, lines, bet, values):
    """
    Check if the user has won on any lines.
    A win occurs when all symbols in a row are the same.
    """
    winnings = 0
    winning_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winnings += values[symbol] * bet
            winning_lines.append(line + 1)

    return winnings, winning_lines


def display_winnings(winnings, winning_lines):
    """
    Display the winning information to the user.
    """
    if winnings > 0:
        print(f"Congratulations! You won ${winnings}!")
    else:
        print("Better luck next time!")

    if winning_lines:
        print(f"You won on line(s): {', '.join(map(str, winning_lines))}")
    else:
        print("No winning lines this time.")


def spin(balance):
    """
    Main game spin function.
    """
    show_paytable()
    lines = get_number_of_lines()
    while True:
        bet = get_bet()
        total_bet = bet * lines

        if total_bet > balance:
            print(
                f"You do not have enough to bet that amount, your current balance is: ${balance}")
        else:
            break

    print(f"You are betting ${bet} on {lines} lines. Total bet is equal to: ${total_bet}")

    slots = get_slot_machine_spin(ROWS, COLS, symbol_count)
    print_slot_machine(slots)
    winnings, winning_lines = check_winnings(slots, lines, bet, symbol_value)
    display_winnings(winnings, winning_lines)
    return winnings - total_bet


def main():
    """
    Main game loop.
    """
    print("Welcome to Python Slot Machine!")
    print("Try your luck and win big!\n")

    balance = deposit()
    while True:
        if balance <= 0:
            print("You're out of money! Game over.")
            break
        print(f"Current balance: ${balance}")
        answer = input("Press enter to play (q to quit): ")
        if answer == "q":
            break
        balance += spin(balance)

    print(f"\nThanks for playing! You left with ${balance}")


main()
