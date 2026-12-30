
import csv
import os
from datetime import datetime

CSV_FILE = "portfolio_transactions.csv"


def calculate_performance(buy_price, current_price, quantity):
    investment = buy_price * quantity
    current_value = current_price * quantity
    profit_loss = current_value - investment

    percentage = (profit_loss / investment) * 100

    return investment, current_value, profit_loss, percentage


def add_stock():
    print("\n--- Add Stock to Portfolio ---")

    ticker = input("Enter stock ticker symbol: ").strip().upper()

    if not ticker:
        print("Ticker symbol cannot be empty.")
        return

    try:
        buy_price = float(input("Enter buy price per share: "))
        current_price = float(input("Enter current price per share: "))
        quantity = int(input("Enter number of shares: "))

        if buy_price <= 0 or current_price < 0 or quantity <= 0:
            print("Prices and quantity must be positive (current price may be zero).")
            return

    except ValueError:
        print("Please enter valid numeric values.")
        return

    investment, current_value, profit_loss, percentage = calculate_performance(
        buy_price, current_price, quantity
    )

    file_exists = os.path.isfile(CSV_FILE)

    try:
        with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            if not file_exists or os.path.getsize(CSV_FILE) == 0:
                writer.writerow([
                    "Date", "Ticker", "Buy Price", "Current Price",
                    "Quantity", "Investment", "Current Value",
                    "Profit/Loss", "Gain/Loss Percentage"
                ])

            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                ticker,
                buy_price,
                current_price,
                quantity,
                round(investment, 2),
                round(current_value, 2),
                round(profit_loss, 2),
                round(percentage, 2)
            ])

        print(f"\n{ticker} added successfully!")
        print(f"Total Investment: {investment:.2f}")
        print(f"Current Value:    {current_value:.2f}")
        print(f"Profit/Loss:      {profit_loss:.2f}")
        print(f"Gain/Loss:        {percentage:.2f}%")
        print(f"Transaction saved to {CSV_FILE}")

    except OSError as error:
        print(f"Error saving transaction: {error}")


def view_portfolio():
    print("\n--- Portfolio Summary ---")

    if not os.path.exists(CSV_FILE):
        print("No transactions found. Add a stock first.")
        return

    total_investment = 0
    total_current_value = 0

    try:
        with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            rows = list(reader)

            if not rows:
                print("No transactions found.")
                return

            print("-" * 85)
            print(f"{'Ticker':<10}{'Quantity':<10}{'Investment':<15}"
                  f"{'Current Value':<16}{'Profit/Loss':<15}{'Gain/Loss %':<12}")
            print("-" * 85)

            for row in rows:
                investment = float(row["Investment"])
                current_value = float(row["Current Value"])

                total_investment += investment
                total_current_value += current_value

                print(
                    f"{row['Ticker']:<10}"
                    f"{row['Quantity']:<10}"
                    f"{investment:<15.2f}"
                    f"{current_value:<16.2f}"
                    f"{float(row['Profit/Loss']):<15.2f}"
                    f"{float(row['Gain/Loss Percentage']):<12.2f}"
                )

            total_profit_loss = total_current_value - total_investment

            total_percentage = (
                (total_profit_loss / total_investment) * 100
                if total_investment else 0
            )

            print("-" * 85)
            print(f"Total Investment: {total_investment:.2f}")
            print(f"Total Current Value: {total_current_value:.2f}")
            print(f"Overall Profit/Loss: {total_profit_loss:.2f}")
            print(f"Overall Gain/Loss: {total_percentage:.2f}%")

    except (OSError, KeyError, ValueError) as error:
        print(f"Error reading portfolio: {error}")


def main():
    while True:
        print("\n====================================")
        print("     STOCK PORTFOLIO TRACKER")
        print("====================================")
        print("1. Add Stock")
        print("2. View Portfolio")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            add_stock()
        elif choice == "2":
            view_portfolio()
        elif choice == "3":
            print("Thank you for using Stock Portfolio Tracker!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
