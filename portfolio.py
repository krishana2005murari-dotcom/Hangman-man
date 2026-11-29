import csv

def get_current_price(ticker):
    try:
        import yfinance as yf

        stock = yf.Ticker(ticker)
        price = stock.fast_info.get("last_price")

        if price and price > 0:
            return float(price)

    except Exception:
        pass

    print("Live price not available.")
    return float(input("Enter current stock price manually: "))


def main():
    portfolio = []

    print("================================")
    print("  STOCK PORTFOLIO TRACKER")
    print("================================")

    while True:
        ticker = input("\nEnter stock symbol (e.g. TCS.NS): ").strip().upper()

        if not ticker:
            print("Stock symbol cannot be empty.")
            continue

        try:
            buy_price = float(input("Enter buy price: "))
            shares = int(input("Enter number of shares: "))

            if buy_price <= 0 or shares <= 0:
                print("Price and shares must be positive.")
                continue

            current_price = get_current_price(ticker)

            if current_price <= 0:
                print("Invalid current price.")
                continue

            investment = buy_price * shares
            current_value = current_price * shares
            profit_loss = current_value - investment

            portfolio.append({
                "Stock": ticker,
                "Buy Price": buy_price,
                "Current Price": current_price,
                "Shares": shares,
                "Investment": investment,
                "Current Value": current_value,
                "Profit/Loss": profit_loss
            })

            print("\nStock added successfully!")

        except ValueError:
            print("Please enter valid numbers.")
            continue

        choice = input("\nAdd another stock? (yes/no): ").lower()

        if choice != "yes":
            break

    if not portfolio:
        print("No stock records found.")
        return

    filename = "portfolio_summary.csv"

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=portfolio[0].keys()
        )
        writer.writeheader()
        writer.writerows(portfolio)

    total_investment = sum(
        item["Investment"] for item in portfolio
    )

    total_value = sum(
        item["Current Value"] for item in portfolio
    )

    total_profit_loss = total_value - total_investment

    print("\n========== PORTFOLIO REPORT ==========")

    for item in portfolio:
        print("\nStock:", item["Stock"])
        print("Investment:", item["Investment"])
        print("Current Value:", item["Current Value"])
        print("Profit/Loss:", item["Profit/Loss"])

    print("\nTotal Investment:", total_investment)
    print("Total Current Value:", total_value)
    print("Total Profit/Loss:", total_profit_loss)

    print("\nReport saved as", filename)


if __name__ == "__main__":
    main()
