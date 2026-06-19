stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 170,
    "MSFT": 450,
    "AMZN": 210
}

print("Available stocks:")

for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

total_investment = 0

number_of_stocks = int(input("\nHow many stocks do you want to enter? "))

for i in range(number_of_stocks):

    stock_name = input("\nEnter stock name: ").upper()

    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:

        investment = stock_prices[stock_name] * quantity

        total_investment += investment

        print(f"{stock_name} investment value: ${investment}")

    else:

        print("Stock not available.")

print(f"\nTotal Investment Value: ${total_investment}")