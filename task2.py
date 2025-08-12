# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 2700,
    "AMZN": 3300,
    "MSFT": 350
}

# Dictionary to store user's stocks
portfolio = {}

# Taking user input
print("Enter your stocks (type 'done' to finish):")
while True:
    stock = input("Stock symbol (e.g., AAPL): ").upper()
    if stock == 'DONE':
        break
    if stock not in stock_prices:
        print("Stock not found. Available stocks:", ', '.join(stock_prices.keys()))
        continue
    try:
        quantity = int(input(f"Quantity of {stock}: "))
        if quantity < 0:
            raise ValueError
        portfolio[stock] = portfolio.get(stock, 0) + quantity
    except ValueError:
        print("Please enter a valid non-negative integer for quantity.")

# Calculate total investment
total_value = 0
print("\nYour Portfolio Summary:")
print("-" * 30)
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_value += value
    print(f"{stock}: {qty} shares × ${price} = ${value}")
print("-" * 30)
print(f"Total Investment: ${total_value}")

# Optionally save to a file
save = input("\nDo you want to save this to a file? (yes/no): ").lower()
if save == "yes":
    file_format = input("Choose file format - txt or csv: ").lower()
    if file_format == "txt":
        with open("portfolio.txt", "w") as f:
            for stock, qty in portfolio.items():
                f.write(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${stock_prices[stock] * qty}\n")
            f.write(f"Total Investment: ${total_value}\n")
        print("Saved to portfolio.txt")
    elif file_format == "csv":
        with open("portfolio.csv", "w") as f:
            f.write("Stock,Quantity,Price,Value\n")
            for stock, qty in portfolio.items():
                price = stock_prices[stock]
                f.write(f"{stock},{qty},{price},{price * qty}\n")
            f.write(f",,,Total: ${total_value}")
        print("Saved to portfolio.csv")
    else:
        print("Invalid file format. Not saved.")
