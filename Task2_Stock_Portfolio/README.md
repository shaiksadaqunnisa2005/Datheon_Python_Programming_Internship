# Task 2: Stock Portfolio Performance Tracker

## About
A Python-based Stock Portfolio Performance Tracker that calculates investment value, current portfolio value, and profit or loss for each stock holding.

## Features
- Add stock ticker symbols.
- Enter buy price, current price, and quantity.
- Calculate total investment value.
- Calculate current stock value.
- Calculate profit or loss.
- Display percentage gain or loss.
- Save transaction records in a CSV file.
- View saved portfolio transactions and total portfolio performance.
- Input validation for incorrect values.

## Technologies Used
- Python 3
- CSV module
- OS module
- Datetime module

## Project Structure
```text
Task2_Stock_Portfolio/
│
├── stock_portfolio.py
├── portfolio_transactions.csv
└── README.md
```

## How to Run
1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

```bash
python stock_portfolio.py
```

4. Select an option from the menu:
   - Add Stock
   - View Portfolio
   - Exit

## Sample Test
| Input | Value |
|---|---:|
| Stock Symbol | TCS |
| Buy Price | 3500 |
| Current Price | 3800 |
| Quantity | 10 |

**Expected Results:**
- Total Investment: 35000
- Current Value: 38000
- Profit: 3000
- Gain: 8.57%

## Note
Stock prices are entered manually by the user. This project does not fetch live stock market prices.

## Learning Outcomes
- Python functions and modular programming.
- File handling using CSV.
- Input validation and exception handling.
- Basic financial calculations.
- Reading and writing structured data.
