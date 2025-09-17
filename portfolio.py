import csv

# Hardcoded dictionary for stock prices (key: stock symbol, value: price per share)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 2800,
    "MSFT": 300
}

# Dictionary to store quantities of stocks owned (key: stock symbol, value: quantity)
stock_quantities = {}

def get_user_input():
    """
    Collect user input for stock symbols and quantities.
    Validate stock symbols against the predefined price dictionary.
    """
    print("Enter stock symbols and quantities. Type 'done' to finish input.")
    while True:
        stock = input("Enter stock symbol: ").upper()
        if stock == 'DONE':
            break
        if stock not in stock_prices:
            print("Stock price not defined for this symbol. Please try another.")
            continue
        try:
            quantity = int(input("Enter quantity: "))
            if quantity < 0:
                print("Quantity cannot be negative. Please enter again.")
                continue
            # Add quantity to the dictionary (sum if already exists)
            stock_quantities[stock] = stock_quantities.get(stock, 0) + quantity
        except ValueError:
            print("Invalid quantity. Please enter a numeric value.")

def calculate_total_investment():
    """
    Calculate total investment value by multiplying quantities with hardcoded prices.
    """
    total = 0
    for stock, qty in stock_quantities.items():
        total += stock_prices[stock] * qty
    return total

def save_to_file(total):
    """
    Optionally save the portfolio details and total investment to a .txt or .csv file.
    """
    while True:
        save_choice = input("Do you want to save the result? (yes/no): ").strip().lower()
        if save_choice == 'yes':
            file_type = input("Save as .txt or .csv? ").strip().lower()
            if file_type == 'txt':
                with open("investment_summary.txt", "w") as file:
                    file.write("Stock Portfolio Investment Summary\n")
                    for stock, qty in stock_quantities.items():
                        file.write(f"{stock}: {qty} shares x ${stock_prices[stock]} = ${stock_prices[stock]*qty}\n")
                    file.write(f"\nTotal Investment: ${total}\n")
                print("Saved as investment_summary.txt")
                break
            elif file_type == 'csv':
                with open("investment_summary.csv", "w", newline='') as csvfile:
                    fieldnames = ['Stock', 'Quantity', 'Price per Share', 'Total Value']
                    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                    writer.writeheader()
                    for stock, qty in stock_quantities.items():
                        writer.writerow({
                            'Stock': stock,
                            'Quantity': qty,
                            'Price per Share': stock_prices[stock],
                            'Total Value': stock_prices[stock]*qty
                        })
                    writer.writerow({
                        'Stock': 'TOTAL',
                        'Quantity': '',
                        'Price per Share': '',
                        'Total Value': total
                    })
                print("Saved as investment_summary.csv")
                break
            else:
                print("Invalid file type. Please enter either 'txt' or 'csv'.")
        elif save_choice == 'no':
            print("Result not saved.")
            break
        else:
            print("Please answer with 'yes' or 'no'.")

# Main program execution
get_user_input()
total_investment = calculate_total_investment()
print(f"\nTotal Investment based on defined prices: ${total_investment}")
save_to_file(total_investment)
