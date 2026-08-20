"""
TASK 2: Stock Portfolio Tracker
---------------------------------
A simple stock tracker that calculates total investment value
based on manually defined (hardcoded) stock prices.

Key concepts used: dictionary, input/output, basic arithmetic,
file handling (optional save to .txt / .csv)
"""

import csv
from datetime import datetime

# Hardcoded dictionary of stock prices (per share, in USD)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 145,
    "MSFT": 410,
    "NFLX": 630,
}


def show_available_stocks():
    print("\nAvailable stocks and current prices:")
    print("-" * 32)
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<6} ${price}")
    print("-" * 32)


def get_portfolio_from_user():
    """Ask the user to enter stock symbols and quantities."""
    portfolio = {}  # symbol -> quantity

    print("\nEnter your stock holdings one at a time.")
    print("Type 'done' as the symbol when you're finished.\n")

    while True:
        symbol = input("Stock symbol (e.g. AAPL): ").upper().strip()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print(f"'{symbol}' is not in our price list. Please choose from the list above.\n")
            continue

        qty_input = input(f"Quantity of {symbol} you own: ").strip()

        if not qty_input.isdigit() or int(qty_input) <= 0:
            print("Please enter a valid positive whole number for quantity.\n")
            continue

        quantity = int(qty_input)

        # If the stock is already in the portfolio, add to the existing quantity
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print(f"Added {quantity} share(s) of {symbol}.\n")

    return portfolio


def calculate_investment(portfolio):
    """Calculate value per stock and total investment value."""
    breakdown = []
    total = 0

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity
        total += value
        breakdown.append((symbol, quantity, price, value))

    return breakdown, total


def display_summary(breakdown, total):
    print("\n" + "=" * 46)
    print("           PORTFOLIO SUMMARY")
    print("=" * 46)
    print(f"{'Symbol':<8}{'Qty':<6}{'Price':<10}{'Value':<10}")
    print("-" * 46)
    for symbol, quantity, price, value in breakdown:
        print(f"{symbol:<8}{quantity:<6}${price:<9}${value:<9}")
    print("-" * 46)
    print(f"TOTAL INVESTMENT VALUE: ${total:,.2f}")
    print("=" * 46)


def save_to_file(breakdown, total):
    """Optionally save the portfolio summary to a .txt or .csv file."""
    choice = input("\nSave this summary to a file? (y/n): ").lower().strip()
    if choice != "y":
        return

    file_format = input("Choose format - 'txt' or 'csv': ").lower().strip()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if file_format == "csv":
        filename = f"portfolio_{timestamp}.csv"
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Symbol", "Quantity", "Price", "Value"])
            for row in breakdown:
                writer.writerow(row)
            writer.writerow([])
            writer.writerow(["Total Investment", "", "", total])
        print(f"Saved to {filename}")

    elif file_format == "txt":
        filename = f"portfolio_{timestamp}.txt"
        with open(filename, "w") as f:
            f.write("PORTFOLIO SUMMARY\n")
            f.write("=" * 30 + "\n")
            for symbol, quantity, price, value in breakdown:
                f.write(f"{symbol}: {quantity} shares x ${price} = ${value}\n")
            f.write("-" * 30 + "\n")
            f.write(f"Total Investment: ${total:,.2f}\n")
        print(f"Saved to {filename}")

    else:
        print("Unrecognized format, skipping save.")


def main():
    print("=" * 46)
    print("       STOCK PORTFOLIO TRACKER")
    print("=" * 46)

    show_available_stocks()
    portfolio = get_portfolio_from_user()

    if not portfolio:
        print("\nNo stocks entered. Exiting.")
        return

    breakdown, total = calculate_investment(portfolio)
    display_summary(breakdown, total)
    save_to_file(breakdown, total)

    print("\nThanks for using the Stock Portfolio Tracker!")


if __name__ == "__main__":
    main()
