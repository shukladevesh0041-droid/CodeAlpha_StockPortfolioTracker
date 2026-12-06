
# CodeAlpha Task 2 - Stock Portfolio Tracker

# Dictionary containing predefined stock prices
# These are sample prices, not live market prices.
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "GOOGL": 175,
    "AMZN": 190
}

# Dictionary to store user's stock quantities
portfolio = {}

print("====================================")
print("       STOCK PORTFOLIO TRACKER")
print("====================================")

print("\nAvailable Stocks and Prices:")

for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

print("\nEnter stock names and quantities.")
print("Type DONE when you finish adding stocks.")

# Take stock details from the user
while True:

    stock_name = input("\nEnter stock name: ").strip().upper()

    # Stop taking input
    if stock_name == "DONE":
        break

    # Check whether stock exists
    if stock_name not in stock_prices:
        print("Stock not available! Please try again.")
        continue

    # Take stock quantity
    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid whole number.")
        continue

    # Store or update stock quantity
    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

    print("Stock added successfully!")


# Calculate and display total investment
if not portfolio:

    print("\nNo stocks were added to your portfolio.")

else:

    total_investment = 0

    print("\n====================================")
    print("       PORTFOLIO SUMMARY")
    print("====================================")

    print(f"{'Stock':<10}{'Quantity':<10}{'Price':<12}{'Value'}")
    print("-" * 48)

    report = [
        "STOCK PORTFOLIO SUMMARY",
        "Stock       Quantity    Price       Value",
        "-" * 48
    ]

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        investment = price * quantity

        total_investment += investment

        print(
            f"{stock:<10}{quantity:<10}${price:<11.2f}${investment:.2f}"
        )

        report.append(
            f"{stock:<10}{quantity:<10}${price:<11.2f}${investment:.2f}"
        )

    print("-" * 48)
    print(f"Total Investment: ${total_investment:.2f}")

    report.append("-" * 48)
    report.append(f"Total Investment: ${total_investment:.2f}")

    # Ask whether the user wants to save the report
    save_choice = input(
        "\nDo you want to save the report? (yes/no): "
    ).strip().lower()

    if save_choice == "yes":

        try:
            with open("portfolio_summary.txt", "w") as file:
                file.write("\n".join(report))

            print("Portfolio report saved successfully!")

        except OSError:
            print("Unable to save the report.")

    print("\nThank you for using Stock Portfolio Tracker!")
