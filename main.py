
import json
import os
import hashlib

from inventory import (
    add_food,
    view_inventory,
    check_expiry,
    remove_food
)
from expiry import(
    expiry_alerts,
    use_first_suggestions
    ) 
from recipes import (
    suggest_recipes, 
    manage_leftovers)
FILE_NAME = "users.json"


# Load registered users
def load_users():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Unable to load user data.")
            return {}
    return {}


# Save registered users
def save_users(users):
    with open(FILE_NAME, "w") as file:
        json.dump(users, file, indent=4)


# Hash password
def encrypt_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# Registration
def register():
    users = load_users()

    print("\n===== FOOD SAVER REGISTRATION =====")

    username = input("Enter username: ").strip()

    if not username:
        print("Username cannot be empty!")
        return

    if username in users:
        print("Username already exists!")
        return

    password = input("Create password: ")

    if len(password) < 6:
        print("Password must contain at least 6 characters!")
        return

    confirm_password = input("Confirm password: ")

    if password != confirm_password:
        print("Passwords do not match!")
        return

    users[username] = encrypt_password(password)
    save_users(users)

    print("\nRegistration successful!")


# Login
def login():
    users = load_users()

    print("\n===== FOOD SAVER LOGIN =====")

    username = input("Enter username: ").strip()
    password = input("Enter password: ")

    if username in users:
        if users[username] == encrypt_password(password):
            print("\nLogin successful!")
            print("Welcome to Food Saver,", username)
            return username

    print("\nInvalid username or password!")
    return None


# Main dashboard
def main_menu(username):

    while True:

        print("\n========== FOOD SAVER ==========")
        print("Welcome,", username)

        print("\n1. Add Food Items")
        print("2. View Food Inventory")
        print("3. Check Expiry Dates")
        print("4. Expiry Alerts")
        print("5. Use First Suggestions")
        print("6. Recipe Suggestions")
        print("7. Manage Leftovers")
        print("8. Remove Food Item")
        print("9. Logout")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_food()

        elif choice == "2":
            view_inventory()

        elif choice == "3":
            check_expiry()

        elif choice == "4":
            expiry_alerts()

        elif choice == "5":
            use_first_suggestions()

        elif choice == "6":
            suggest_recipes()

        elif choice == "7":
            manage_leftovers()

        elif choice == "8":
            remove_food()

        elif choice == "9":
            print("\nLogging out successfully!")
            break

        else:
            print("\nInvalid choice! Please select 1-9.")


# Main application
def main():

    while True:

        print("\n================================")
        print("       WELCOME TO FOOD SAVER")
        print("================================")

        print("\n1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            register()

        elif choice == "2":
            username = login()

            if username:
                main_menu(username)

        elif choice == "3":
            print("\nThank you for using Food Saver!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()
