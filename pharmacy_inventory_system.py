"""
Task 2: Smart Pharmacy Inventory and Sales System
Topic : Loops (for, range(), conditions inside loops, counters, accumulators)

The program processes a number of medicines, checks stock, calculates the sale
amount and remaining stock, shows low-stock warnings and prints a final report.
"""

LOW_STOCK_LIMIT = 10   # remaining stock below this needs restocking


def read_text(prompt):
    """Keep asking until the text is not empty."""
    while True:
        text = input(prompt).strip()
        if text == "":
            print("  Error: This field cannot be empty.")
        else:
            return text


def read_int(prompt, minimum):
    """Read a whole number that is at least `minimum`."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("  Error: Please enter a whole number.")
            continue
        if value < minimum:
            print(f"  Error: Value must be at least {minimum}.")
        else:
            return value


def read_price(prompt):
    """Read a price that must be greater than zero."""
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
        except ValueError:
            print("  Error: Please enter a valid price.")
            continue
        if value <= 0:
            print("  Error: Price must be greater than 0.")
        else:
            return value


def main():
    print("=" * 55)
    print("   SMART PHARMACY INVENTORY AND SALES SYSTEM")
    print("=" * 55)

    total_medicines = read_int("How many medicines do you want to process? ", 1)

    total_revenue = 0.0     # accumulator: adds every sale amount
    restock_count = 0       # counter: medicines with low remaining stock
    restock_names = []      # names of medicines to restock (for the report)

    # ---------- Loop: one iteration per medicine ----------
    for number in range(1, total_medicines + 1):
        print(f"\n--- Medicine {number} of {total_medicines} ---")
        name = read_text("Medicine name: ")
        stock = read_int("Current stock (units): ", 0)
        price = read_price("Price per unit (Rs.): ")

        # Quantity sold must be available in stock; ask again if it is not
        while True:
            quantity_sold = read_int("Quantity sold: ", 0)
            if quantity_sold > stock:
                print(f"  Error: Only {stock} units in stock. "
                      f"Cannot sell {quantity_sold}. Try again.")
            else:
                break

        # ---------- Calculations ----------
        sale_amount = quantity_sold * price
        remaining_stock = stock - quantity_sold
        total_revenue += sale_amount

        print(f"Sale amount     : Rs. {sale_amount:,.2f}")
        print(f"Remaining stock : {remaining_stock}")

        # ---------- Low-stock check ----------
        if remaining_stock < LOW_STOCK_LIMIT:
            print(f"WARNING: Low stock for {name}! Only {remaining_stock} left.")
            restock_count += 1
            restock_names.append(name)

    # ---------- Final report ----------
    print("\n" + "=" * 55)
    print("            FINAL DAILY REPORT")
    print("=" * 55)
    print(f"Medicines processed         : {total_medicines}")
    print(f"Total revenue               : Rs. {total_revenue:,.2f}")
    print(f"Medicines needing restock   : {restock_count}")
    if restock_count > 0:
        print("Restock list                : " + ", ".join(restock_names))
    print("=" * 55)


if __name__ == "__main__":
    main()
