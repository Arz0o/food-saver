
import json
import os

FILE_NAME = "inventory.json"

# Load food inventory
def load_inventory():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Unable to load inventory.")
            return []
    return []


# Recipe database
recipes = {
    "Vegetable Sandwich": ["bread", "tomato", "onion", "potato"],
    "Fruit Salad": ["apple", "banana", "orange"],
    "Vegetable Pulao": ["rice", "carrot", "peas", "onion"],
    "Potato Paratha": ["potato", "flour", "onion"],
    "Banana Smoothie": ["banana", "milk", "sugar"]
}


# Suggest recipes based on available food
def suggest_recipes():
    inventory = load_inventory()

    print("\n===== RECIPE SUGGESTIONS =====")

    if not inventory:
        print("Your inventory is empty!")
        return

    available_food = set()

    for item in inventory:
        available_food.add(item["name"].strip().lower())

    found = False

    for recipe, ingredients in recipes.items():
        matched = [
            ingredient for ingredient in ingredients
            if ingredient in available_food
        ]

        missing = [
            ingredient for ingredient in ingredients
            if ingredient not in available_food
        ]

        if len(matched) >= 2:
            found = True
            print("\nRecipe:", recipe)
            print("Available ingredients:", ", ".join(matched))

            if missing:
                print("Missing ingredients:", ", ".join(missing))
            else:
                print("All ingredients are available!")

    if not found:
        print("No matching recipes found.")


# Manage leftover food
def manage_leftovers():
    inventory = load_inventory()

    print("\n===== LEFTOVER MANAGEMENT =====")

    if not inventory:
        print("Your inventory is empty!")
        return

    food_name = input("Enter leftover food name: ").strip().lower()

    if not food_name:
        print("Food name cannot be empty!")
        return

    found = False

    for item in inventory:
        if item["name"].strip().lower() == food_name:
            found = True

            print("\nFood:", item["name"])
            print("Current quantity:", item["quantity"])

            try:
                used = float(input("Enter quantity used: "))

                if used <= 0:
                    print("Quantity must be greater than zero!")
                    return

                if used > item["quantity"]:
                    print("You cannot use more than the available quantity!")
                    return

                item["quantity"] -= used

                with open(FILE_NAME, "w") as file:
                    json.dump(inventory, file, indent=4)

                print("\nLeftover quantity updated successfully!")
                print("Remaining quantity:", item["quantity"])

            except ValueError:
                print("Please enter a valid quantity.")

            break

    if not found:
        print("Food item not found in inventory.")
