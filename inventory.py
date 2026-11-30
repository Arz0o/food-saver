
import json
import os
from datetime import datetime, date, timedelta

FILE_NAME = "inventory.json"


# Load inventory
def load_inventory():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Unable to load inventory.")
            return []
    return []


# Save inventory
def save_inventory(inventory):
    with open(FILE_NAME, "w") as file:
        json.dump(inventory, file, indent=4)


# Add food item
def add_food():
    inventory = load_inventory()

    print("\n===== ADD FOOD ITEM =====")

    name = input("Enter food name: ").strip()

    if not name:
        print("Food name cannot be empty!")
        return

    try:
        quantity = float(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            return

        purchase_input = input("Enter purchase date (DD-MM-YYYY): ")
        purchase_date = datetime.strptime(
            purchase_input, "%d-%m-%Y"
        ).date()

        if purchase_date > date.today():
            print("Purchase date cannot be in the future!")
            return

        storage_days = int(input("Enter estimated storage days: "))

        if storage_days <= 0:
            print("Storage days must be greater than zero!")
            return

    except ValueError:
        print("Invalid input! Please enter correct values.")
        return

    expiry_date = purchase_date + timedelta(days=storage_days)

    food_item = {
        "name": name,
        "quantity": quantity,
        "purchase_date": purchase_date.strftime("%d-%m-%Y"),
        "storage_days": storage_days,
        "expiry_date": expiry_date.strftime("%d-%m-%Y")
    }

    inventory.append(food_item)
    save_inventory(inventory)

    print("\nFood item added successfully!")
    print("Estimated Expiry Date:", expiry_date.strftime("%d-%m-%Y"))


# View food inventory
def view_inventory():
    inventory = load_inventory()

    print("\n===== FOOD INVENTORY =====")

    if not inventory:
        print("Your inventory is empty!")
        return

    for i, item in enumerate(inventory, start=1):
        print("\nItem Number:", i)
        print("Food Name:", item["name"])
        print("Quantity:", item["quantity"])
        print("Purchase Date:", item["purchase_date"])
        print("Storage Duration:", item["storage_days"], "days")
        print("Expiry Date:", item["expiry_date"])


# Check expiry dates
def check_expiry():
    inventory = load_inventory()

    print("\n===== EXPIRY DATE CHECK =====")

    if not inventory:
        print("No food items available!")
        return

    today = date.today()

    for item in inventory:
        expiry_date = datetime.strptime(
            item["expiry_date"], "%d-%m-%Y"
        ).date()

        remaining_days = (expiry_date - today).days

        print("\nFood:", item["name"])
        print("Expiry Date:", item["expiry_date"])

        if remaining_days < 0:
            print("Status: Expired!")

        elif remaining_days == 0:
            print("Status: Expires today!")

        else:
            print("Days Remaining:", remaining_days)


# Remove food item
def remove_food():
    inventory = load_inventory()

    if not inventory:
        print("\nInventory is empty!")
        return

    view_inventory()

    try:
        choice = int(input("\nEnter item number to remove: "))

        if choice < 1 or choice > len(inventory):
            print("Invalid item number!")
            return

        removed_item = inventory.pop(choice - 1)
        save_inventory(inventory)

        print(removed_item["name"], "removed successfully!")

    except ValueError:
        print("Please enter a valid number.")
