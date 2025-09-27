def stock_portfolio_tracker():
    # Hardcoded stock prices
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 165,
        "MSFT": 420,
        "AMZN": 190
    }

    portfolio = {}
    total_value = 0.0

    print("Stock Portfolio Tracker")
    print("Available stocks:", ", ".join(stock_prices.keys()))
    print("Enter 'done' to finish.\n")

    # Input loop for stocks and quantities
    while True:
        stock = input("Enter stock symbol (or 'done'): ").upper()
        if stock == "DONE":
            break
        if stock not in stock_prices:
            print("Invalid stock. Choose from:", ", ".join(stock_prices.keys()))
            continue
        
        try:
            quantity = int(input(f"Enter quantity for {stock}: "))
            if quantity < 0:
                print("Quantity must be non-negative.")
                continue
            portfolio[stock] = quantity
        except ValueError:
            print("Enter a valid number.")
            continue

    # Display portfolio summary
    if portfolio:
        print("\nPortfolio Summary:")
        print("Stock | Qty | Price | Value")
        print("-" * 30)
        for stock, qty in portfolio.items():
            value = qty * stock_prices[stock]
            total_value += value
            print(f"{stock:5} | {qty:3} | ${stock_prices[stock]:.2f} | ${value:.2f}")
        print(f"\nTotal Value: ${total_value:.2f}")

        # Save to CSV option
        save = input("\nSave to CSV? (y/n): ").lower()
        if save == "y":
            try:
                with open("portfolio.csv", "w") as file:
                    file.write("Stock,Quantity,Price,Value\n")
                    for stock, qty in portfolio.items():
                        value = qty * stock_prices[stock]
                        file.write(f"{stock},{qty},{stock_prices[stock]:.2f},{value:.2f}\n")
                    file.write(f"Total,,,{total_value:.2f}\n")
                print("Saved to portfolio.csv")
            except Exception as e:
                print(f"Error saving: {e}")
    else:
        print("\nNo stocks added.")

if __name__ == "_main_":
    stock_portfolio_tracker()