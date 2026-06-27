# ==========================================
# INVENTORY MANAGEMENT SYSTEM
# ==========================================

import os

inventory = {}
transactions = []


# ------------------------------------------
# Load inventory from file
# ------------------------------------------
def load_inventory():

    if os.path.exists("inventory.txt"):

        file = open("inventory.txt", "r")

        for line in file:

            data = line.strip().split(",")

            if len(data) == 6:

                pid = data[0]

                inventory[pid] = {
                    "name": data[1],
                    "category": data[2],
                    "price": float(data[3]),
                    "quantity": int(data[4]),
                    "reorder": int(data[5])
                }

        file.close()


# ------------------------------------------
# Save inventory to file
# ------------------------------------------
def save_inventory():

    file = open("inventory.txt", "w")

    for pid, data in inventory.items():

        file.write(
            f"{pid},"
            f"{data['name']},"
            f"{data['category']},"
            f"{data['price']},"
            f"{data['quantity']},"
            f"{data['reorder']}\n"
        )

    file.close()


# ------------------------------------------
# Transaction Log
# ------------------------------------------
def log_transaction(pid, action, qty):
    transactions.append((pid, action, qty))


# ------------------------------------------
# Add Product
# ------------------------------------------
def add_product():

    pid = input("Enter Product ID : ").upper()

    if pid in inventory:
        print("Product ID already exists.")
        return

    name = input("Enter Product Name : ")
    category = input("Enter Category : ")

    try:
        price = float(input("Enter Price : "))
        quantity = int(input("Enter Quantity : "))
        reorder = int(input("Enter Reorder Level : "))

    except ValueError:
        print("Invalid Input!")
        return

    inventory[pid] = {
        "name": name,
        "category": category,
        "price": price,
        "quantity": quantity,
        "reorder": reorder
    }

    print("Product Added Successfully!")


# ------------------------------------------
# Stock In
# ------------------------------------------
def stock_in():

    pid = input("Enter Product ID : ").upper()

    if pid not in inventory:
        print("Product Not Found.")
        return

    qty = int(input("Enter Quantity : "))

    inventory[pid]["quantity"] += qty

    log_transaction(pid, "IN", qty)

    print("Stock Added Successfully!")


# ------------------------------------------
# Stock Out
# ------------------------------------------
def stock_out():

    pid = input("Enter Product ID : ").upper()

    if pid not in inventory:
        print("Product Not Found.")
        return

    qty = int(input("Enter Quantity : "))

    if qty > inventory[pid]["quantity"]:
        print("Insufficient Stock!")
        return

    inventory[pid]["quantity"] -= qty

    log_transaction(pid, "OUT", qty)

    print("Stock Removed Successfully!")


# ------------------------------------------
# View Inventory
# ------------------------------------------
def view_inventory():

    if len(inventory) == 0:
        print("No Products Found.")
        return

    print("\n========== INVENTORY ==========")

    for pid, data in inventory.items():

        value = (
            data["price"] *
            data["quantity"]
        )

        print(
            pid,
            "|",
            data["name"],
            "|",
            data["category"],
            "| Price:",
            data["price"],
            "| Qty:",
            data["quantity"],
            "| Value: Rs.",
            value
        )


# ------------------------------------------
# Low Stock Alert
# ------------------------------------------
def low_stock_alert():

    found = False

    print("\n====== LOW STOCK ALERT ======")

    for pid, data in inventory.items():

        if data["quantity"] <= data["reorder"]:

            print(
                "⚠ ALERT :",
                data["name"],
                "is running out of stock."
            )
            print("Product ID :", pid)
            print("Available Quantity :", data["quantity"])
            print("----------------------")

            found = True

    if not found:
        print("No Low Stock Items.")


# ------------------------------------------
# Search Product
# ------------------------------------------
def search_product():

    key = input(
        "Enter Product Name or Category : "
    ).lower()

    found = False

    for pid, data in inventory.items():

        if (
            key in data["name"].lower()
            or
            key in data["category"].lower()
        ):

            print(
                pid,
                "-",
                data["name"],
                "-",
                data["category"]
            )

            found = True

    if not found:
        print("No Product Found.")


# ------------------------------------------
# Total Inventory Value
# ------------------------------------------
def get_total_value():

    total = 0

    for data in inventory.values():

        total += (
            data["price"] *
            data["quantity"]
        )

    return total


# ------------------------------------------
# Inventory Report
# ------------------------------------------
def generate_report():

    categories = set()

    for data in inventory.values():
        categories.add(data["category"])

    low = 0

    for data in inventory.values():

        if data["quantity"] <= data["reorder"]:
            low += 1

    print(
        "\n======= INVENTORY REPORT ======="
    )

    print(
        "Total Products :",
        len(inventory)
    )

    print(
        "Total Stock Value : Rs.",
        get_total_value()
    )

    print(
        "Categories :",
        ", ".join(categories)
    )

    print(
        "Low Stock Items :",
        low
    )

    print(
        "Transactions :",
        len(transactions)
    )


# ==========================================
# MAIN PROGRAM
# ==========================================

load_inventory()

print("Products Loaded :", len(inventory))

while True:

    print(
        "\n===== INVENTORY MANAGEMENT SYSTEM ====="
    )

    print("1. Add Product")
    print("2. Stock In")
    print("3. Stock Out")
    print("4. View Inventory")
    print("5. Low Stock Alert")
    print("6. Search Product")
    print("7. Inventory Report")
    print("8. Save & Exit")

    choice = input("Enter Choice : ")

    if choice == "1":
        add_product()

    elif choice == "2":
        stock_in()

    elif choice == "3":
        stock_out()

    elif choice == "4":
        view_inventory()

    elif choice == "5":
        low_stock_alert()

    elif choice == "6":
        search_product()

    elif choice == "7":
        generate_report()

    elif choice == "8":
        save_inventory()
        print("Inventory Saved Successfully!")
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")