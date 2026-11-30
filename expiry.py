
import json
import os
from datetime import datetime, date

FILE_NAME = "inventory.json"


def load_inventory():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Unable to load inventory.")
            return []
    return []


def expiry_alerts():
    inventory = load_inventory()

    print("\n===== EXPIRY ALERTS =====")

    if not inventory:
        print("Your inventory is empty!")
        return

    today = date.today()
    found = False

    for item in inventory:
        expiry_date = datetime.strptime(
            item["expiry_date"], "%d-%m-%Y"
        ).date()

        remaining_days = (expiry_date - today).days

        if 0 <= remaining_days <= 15:
            found = True
            print("\nFood:", item["name"])
            print("Days remaining:", remaining_days)
            print("Warning: This food is expiring soon!")

        elif remaining_days < 0:
            found = True
            print("\nFood:", item["name"])
            print("Status: Estimated expiry date has passed!")


    if not found:
        print("No expiry alerts. Your food is within its estimated storage period!")


def use_first_suggestions():
    inventory = load_inventory()

    print("\n===== USE FIRST SUGGESTIONS =====")

    if not inventory:
        print("Your inventory is empty!")
        return

    today = date.today()

    active_items = []

    for item in inventory:
        expiry_date = datetime.strptime(
            item["expiry_date"], "%d-%m-%Y"
        ).date()

        remaining_days = (expiry_date - today).days

        if remaining_days >= 0:
            active_items.append((remaining_days, item))

    if not active_items:
        print("No non-expired items available.")
        return

    active_items.sort(key=lambda x: x[0])

    print("\nUse these items first:")

    for days, item in active_items:
        print("\nFood:", item["name"])
        print("Quantity:", item["quantity"])
        print("Days remaining:", days)

        if days == 0:
            print("Priority: Use today!")
        elif days <= 5:
            print("Priority: High")
        elif days <= 15:
            print("Priority: Medium")
        else:
            print("Priority: Low")
