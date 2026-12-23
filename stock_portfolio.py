
stocks = {
    "APPLE": 200,
    "MANGO": 250,
    "BANANA": 150,
    "GUAVA": 180,
    "ORANGE": 220
}

portfolio = {}

print("Welcome to Stock Portfolio Tracker!")

while True:
    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stocks:
        print("Stock not available!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            continue

        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

        print("Stock added successfully!")

    except ValueError:
        print("Please enter a valid quantity!")

total_investment = 0

print("\n========== STOCK PORTFOLIO ==========")

if len(portfolio) == 0:
    print("No stocks added to portfolio.")

else:
    for stock_name, quantity in portfolio.items():

        investment = stocks[stock_name] * quantity

        print("\nStock Name:", stock_name)
        print("Quantity:", quantity)
        print("Price:", stocks[stock_name])
        print("Investment:", investment)

        total_investment += investment

    print("\n====================================")
    print("Total Investment:", total_investment)
    print("====================================")
