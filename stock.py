import os


def stock_tracker():
    # 1. Hardcoded stock prices dictionary
    STOCK_PRICES = {
        "AAPL": 180.50,
        "TSLA": 250.00,
        "GOOGL": 175.25,
        "MSFT": 420.00,
        "NVDA": 900.75,
    }

    # User's portfolio collection
    portfolio = {}

    print("--- Stock Portfolio Tracker ---")
    print("Available tickers in system:", ", ".join(STOCK_PRICES.keys()))
    print("Type 'done' when you are finished entering your stocks.\n")

    # 2. Input Loop: Collect user stock data
    while True:
        ticker = input("Enter Stock Ticker (e.g., AAPL): ").upper().strip()

        if ticker == "DONE":
            break

        # Validate if the stock exists in our dictionary
        if ticker not in STOCK_PRICES:
            print(
                f"Sorry, '{ticker}' is not in our system. Please try a supported ticker."
            )
            continue

        # Get shares quantity with basic validation
        try:
            quantity = float(input(f"Enter number of shares for {ticker}: "))
            if quantity <= 0:
                print("Quantity must be greater than 0.")
                continue
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        # Add or update stock quantity in portfolio
        if ticker in portfolio:
            portfolio[ticker] += quantity
        else:
            portfolio[ticker] = quantity

        print(f"Added {quantity} shares of {ticker} to your tracking list.\n")

    # Check if the portfolio is empty before proceeding
    if not portfolio:
        print("\nNo stocks entered. Exiting program.")
        return

    # 3. Arithmetic: Calculate values and compile results
    total_portfolio_value = 0
    report_lines = []

    report_lines.append("=== YOUR PORTFOLIO REPORT ===")
    report_lines.append(
        f"{'Ticker':<10} | {'Shares':<10} | {'Price ($)':<12} | {'Total Value ($)':<15}"
    )
    report_lines.append("-" * 55)

    for ticker, shares in portfolio.items():
        price = STOCK_PRICES[ticker]
        stock_total_value = shares * price
        total_portfolio_value += stock_total_value

        # Format line with neat padding alignment
        line = f"{ticker:<10} | {shares:<10.2f} | ${price:<11.2f} | ${stock_total_value:<14.2f}"
        report_lines.append(line)

    report_lines.append("-" * 55)
    report_lines.append(f"TOTAL PORTFOLIO VALUE: ${total_portfolio_value:,.2f}")

    # Print report to the console
    print("\n" + "\n".join(report_lines) + "\n")

    # 4. File Handling: Save results to a .txt file
    save_choice = input("Would you like to save this report? (y/n): ").lower().strip()
    if save_choice == "y" or save_choice == "yes":
        filename = "portfolio_report.txt"
        with open(filename, "w") as file:
            file.write("\n".join(report_lines))
        print(f"Success! Report saved to '{os.path.abspath(filename)}'")


if __name__ == "__main__":
    stock_tracker()