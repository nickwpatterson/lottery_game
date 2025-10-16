#!/usr/bin/env python
# coding: utf-8

# In[16]:


import random

ROWS = 3
COLS = 3

MAX_LINES = 3
MAX_BET = 1000
MIN_BET = 1

symbol_count = {
    "A": 3,
    "B": 4,
    "C": 6,
    "D": 8,
}

values = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2,
}

def get_win(columns, lines, bet, values):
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

def get_spin(rows, cols, symbols_dict):
    """Build columns of symbols; each column has `rows` entries."""
    all_symbols = []
    for symbol, count in symbols_dict.items():
        all_symbols.extend([symbol] * count)

    columns = []
    for _ in range(cols):
        current_symbols = all_symbols[:]  # copy so we can remove chosen ones
        column = []
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)
        columns.append(column)
    return columns  # shape: cols x rows (each inner list is a column)

def transpose(columns):
    """Convert columns->rows so printing is row by row."""
    # columns is a list of length COLS, each inner list has length ROWS
    return [list(row) for row in zip(*columns)]

def print_slot_machine(columns):
    """Pretty-print the slot machine grid."""
    rows = transpose(columns)
    for r in rows:
        print(" | ".join(r))

def deposit(): 
    while True:
        amount = input("Your money here: $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                return amount
            else:
                print("Amount must be greater than 0")
        else: 
            print("That's not a number... (Or maybe it has a comma?)")

def get_number_lines():
    while True:
        lines = input(f"Enter the number of lines to bet on (1 - {MAX_LINES}): ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                return lines
            else:
                print(f"Amount must be between 1 and {MAX_LINES}")
        else: 
            print("That's not a number... (Or maybe it has a comma?)")

def get_bet():
    while True:
        bet = input("How much do you want to bet: $")
        if bet.isdigit():
            bet = int(bet)
            if MIN_BET <= bet <= MAX_BET:
                return bet
            else:
                print(f"Amount must be between ${MIN_BET} - ${MAX_BET}")
        else: 
            print("That's not a number... (Or maybe it has a comma?)")

def play(balance):
    lines = get_number_lines()
    while True:
        bet = get_bet()
        total_bet = bet * lines
        if total_bet > balance:
            print(
                f"Your total bet exceeds your balance. "
                f"Balance=${balance}; bet ${bet} on {lines} lines = ${total_bet}"
            )
        else:
            break

    print(f"You are betting ${bet} on {lines} lines. Total bet = ${total_bet}")

    # spin and print
    columns = get_spin(ROWS, COLS, symbol_count)
    print_slot_machine(columns)
    winnings, winning_lines = get_win(columns, lines, bet, values)
    print(f"You won ${winnings}")
    print(f"You won on lines:", *winning_lines)

    return winnings - total_bet

def main():
    balance = deposit()
    while True:
        print(f"Current balance is ${balance}")
        spin = input("Press enter to spin (q to quit).")
        if spin == "q":
            break
        balance += play(balance)

main()


# In[ ]:





# In[ ]:




