"""
Smart Pharmacy Inventory and Sales System
Topic: Loops (for, range(), conditions inside loops, counters, accumulators)

Processes medicines one by one, calculates sales, remaining stock,
total revenue and the number of medicines that need restocking.
"""

LOW_STOCK_LIMIT = 10  # remaining stock below this needs restocking


def get_name():
    """Keep asking until the medicine name is not empty."""
    while True:
        name = input("  Medicine name: ").strip()
        if name == "":
            print("  Error: Name cannot be empty.")
        else:
            return name


def get_int(prompt, minimum):
    """Ask for a whole number >= minimum; re-ask on invalid input."""
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("  Error: Please enter a whole number.")
            continue
        if value < minimum:
            print(f"  Error: Value must be at least {minimum}.")
        else:
            return value


def get_price(prompt):
    """Ask for a price greater than 0; re-ask on invalid input."""
    while True:
        try:
            value = float(input(prompt).strip())
        except ValueError:
            print("  Error: Please enter a valid number.")
            continue
        if value <= 0:
            print("  Error: Price must be greater than 0.")
        else:
            return value


def main():
    print("--- Smart Pharmacy Inventory and Sales System ---")
    total_medicines = get_int("How many medicines do you want to process? ", 1)

    # Accumulators and counters
    total_revenue = 0.0
    restock_count = 0
    processed_count = 0
    restock_list = []

    # Process each medicine with a for loop
    for number in range(1, total_medicines + 1):
        print(f"\nMedicine {number} of {total_medicines}")
        name = get_name()
        stock = get_int("  Current stock (units): ", 0)
        price = get_price("  Price per unit (Rs.): ")

        # Quantity sold must not be more than the available stock
        while True:
            quantity = get_int("  Quantity sold: ", 0)
            if quantity > stock:
                print(f"  Error: Only {stock} units in stock. Enter a valid quantity.")
            else:
                break

        # Calculations
        sale_amount = quantity * price
        remaining_stock = stock - quantity

        total_revenue += sale_amount   # accumulator
        processed_count += 1           # counter

        print(f"  Sale amount     : Rs. {sale_amount:,.2f}")
        print(f"  Remaining stock : {remaining_stock} units")

        # Low-stock check
        if remaining_stock < LOW_STOCK_LIMIT:
            print(f"  WARNING: Low stock for {name}! Restock needed.")
            restock_count += 1
            restock_list.append(name)

    # Final report
    print("\n" + "=" * 45)
    print("        PHARMACY DAILY REPORT")
    print("=" * 45)
    print(f"Medicines processed       : {processed_count}")
    print(f"Total revenue             : Rs. {total_revenue:,.2f}")
    print(f"Medicines needing restock : {restock_count}")
    if restock_count > 0:
        print("Restock list              : " + ", ".join(restock_list))
    print("=" * 45)


if __name__ == "__main__":
    main()
