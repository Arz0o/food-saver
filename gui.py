
import tkinter as tk
from tkinter import ttk, messagebox
import json
import hashlib
import os
from datetime import datetime, date, timedelta

# -------------------- FILES --------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
USERS_FILE = os.path.join(BASE_DIR, "users.json")
INVENTORY_FILE = os.path.join(BASE_DIR, "inventory.json")

BG = "#F5F3E9"
GREEN = "#245C45"
DARK_GREEN = "#173D30"
LIGHT_GREEN = "#E4EFE7"
WHITE = "#FFFFFF"
TEXT = "#26352D"
RED = "#B64040"
ORANGE = "#C17B24"


def load_json(filename, default):
    if not os.path.exists(filename):
        return default

    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
        return data
    except (json.JSONDecodeError, OSError):
        return default


def save_json(filename, data):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_users():
    users = load_json(USERS_FILE, {})

    # Support an empty list from an earlier setup.
    if users == []:
        users = {}

    if not isinstance(users, dict):
        messagebox.showerror(
            "Users file error",
            "users.json does not contain the expected user data.\n"
            "Please keep a backup and check the file."
        )
        return None

    return users


def load_inventory():
    items = load_json(INVENTORY_FILE, [])

    if not isinstance(items, list):
        return []

    return items


def save_inventory(items):
    save_json(INVENTORY_FILE, items)


def password_hash(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def parse_date(value):
    for date_format in ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(value, date_format).date()
        except (ValueError, TypeError):
            pass
    return None


def display_date(value):
    parsed = parse_date(value)
    return parsed.strftime("%d-%m-%Y") if parsed else str(value)


# -------------------- MAIN APPLICATION --------------------

class FoodSaverApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Food Saver")
        self.root.geometry("1100x700")
        self.root.minsize(900, 600)
        self.root.configure(bg=BG)

        self.current_user = None

        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure(
            "Treeview",
            background=WHITE,
            foreground=TEXT,
            rowheight=30,
            fieldbackground=WHITE,
            font=("Arial", 10)
        )
        self.style.configure(
            "Treeview.Heading",
            background=LIGHT_GREEN,
            foreground=DARK_GREEN,
            font=("Arial", 10, "bold")
        )
        self.style.map(
            "Treeview",
            background=[("selected", GREEN)],
            foreground=[("selected", WHITE)]
        )

        self.auth_frame = tk.Frame(root, bg=BG)
        self.app_frame = tk.Frame(root, bg=BG)

        self.show_login()

    # -------------------- AUTHENTICATION --------------------

    def clear_frame(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()

    def show_login(self):
        self.app_frame.pack_forget()
        self.auth_frame.pack(fill="both", expand=True)
        self.clear_frame(self.auth_frame)

        card = tk.Frame(self.auth_frame, bg=WHITE, padx=45, pady=35)
        card.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            card, text="FOOD SAVER",
            font=("Arial", 25, "bold"),
            bg=WHITE, fg=GREEN
        ).pack(pady=(0, 5))

        tk.Label(
            card, text="Welcome back! Login to continue.",
            font=("Arial", 10), bg=WHITE, fg=TEXT
        ).pack(pady=(0, 25))

        tk.Label(card, text="Username", bg=WHITE, fg=TEXT,
                 font=("Arial", 10, "bold")).pack(anchor="w")
        self.login_username = tk.Entry(card, font=("Arial", 12), width=30)
        self.login_username.pack(pady=(5, 15), ipady=7)

        tk.Label(card, text="Password", bg=WHITE, fg=TEXT,
                 font=("Arial", 10, "bold")).pack(anchor="w")
        self.login_password = tk.Entry(
            card, font=("Arial", 12), width=30, show="*"
        )
        self.login_password.pack(pady=(5, 20), ipady=7)

        tk.Button(
            card, text="LOGIN", command=self.login,
            bg=GREEN, fg=WHITE, activebackground=DARK_GREEN,
            activeforeground=WHITE, font=("Arial", 11, "bold"),
            relief="flat", cursor="hand2", width=27, pady=10
        ).pack()

        tk.Button(
            card, text="Create a new account",
            command=self.show_register,
            bg=WHITE, fg=GREEN, relief="flat",
            font=("Arial", 10, "underline"), cursor="hand2"
        ).pack(pady=(15, 0))

        self.login_username.focus_set()

    def show_register(self):
        self.clear_frame(self.auth_frame)

        card = tk.Frame(self.auth_frame, bg=WHITE, padx=45, pady=35)
        card.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            card, text="CREATE ACCOUNT",
            font=("Arial", 22, "bold"),
            bg=WHITE, fg=GREEN
        ).pack(pady=(0, 20))

        tk.Label(card, text="Choose a username", bg=WHITE,
                 fg=TEXT, font=("Arial", 10, "bold")).pack(anchor="w")
        self.register_username = tk.Entry(card, font=("Arial", 12), width=30)
        self.register_username.pack(pady=(5, 15), ipady=7)

        tk.Label(card, text="Create password", bg=WHITE,
                 fg=TEXT, font=("Arial", 10, "bold")).pack(anchor="w")
        self.register_password = tk.Entry(
            card, font=("Arial", 12), width=30, show="*"
        )
        self.register_password.pack(pady=(5, 15), ipady=7)

        tk.Label(card, text="Confirm password", bg=WHITE,
                 fg=TEXT, font=("Arial", 10, "bold")).pack(anchor="w")
        self.confirm_password = tk.Entry(
            card, font=("Arial", 12), width=30, show="*"
        )
        self.confirm_password.pack(pady=(5, 20), ipady=7)

        tk.Button(
            card, text="REGISTER", command=self.register,
            bg=GREEN, fg=WHITE, activebackground=DARK_GREEN,
            activeforeground=WHITE, font=("Arial", 11, "bold"),
            relief="flat", cursor="hand2", width=27, pady=10
        ).pack()

        tk.Button(
            card, text="Back to Login",
            command=self.show_login,
            bg=WHITE, fg=GREEN, relief="flat",
            font=("Arial", 10, "underline"), cursor="hand2"
        ).pack(pady=(15, 0))

    def register(self):
        username = self.register_username.get().strip()
        password = self.register_password.get()
        confirm = self.confirm_password.get()

        if not username or not password or not confirm:
            messagebox.showwarning("Missing details", "Please fill in all fields.")
            return

        if len(username) < 3:
            messagebox.showwarning(
                "Invalid username", "Username must contain at least 3 characters."
            )
            return

        if len(password) < 6:
            messagebox.showwarning(
                "Weak password", "Password must contain at least 6 characters."
            )
            return

        if password != confirm:
            messagebox.showerror("Password error", "Passwords do not match.")
            return

        users = load_users()
        if users is None:
            return

        if username in users:
            messagebox.showerror("Account exists", "This username is already registered.")
            return

        users[username] = password_hash(password)
        save_json(USERS_FILE, users)

        messagebox.showinfo("Success", "Account created! You can now log in.")
        self.show_login()

    def login(self):
        username = self.login_username.get().strip()
        password = self.login_password.get()

        if not username or not password:
            messagebox.showwarning("Missing details", "Enter your username and password.")
            return

        users = load_users()
        if users is None:
            return

        if username in users and users[username] == password_hash(password):
            self.current_user = username
            self.auth_frame.pack_forget()
            self.show_main_app()
        else:
            messagebox.showerror("Login failed", "Incorrect username or password.")

    def logout(self):
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.current_user = None
            self.app_frame.pack_forget()
            self.show_login()

    # -------------------- MAIN LAYOUT --------------------

    def show_main_app(self):
        self.clear_frame(self.app_frame)
        self.app_frame.pack(fill="both", expand=True)

        self.sidebar = tk.Frame(self.app_frame, bg=DARK_GREEN, width=220)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar, text="FOOD SAVER",
            font=("Arial", 19, "bold"),
            bg=DARK_GREEN, fg=WHITE
        ).pack(pady=(30, 5))

        tk.Label(
            self.sidebar, text="Smart Food Management",
            font=("Arial", 9), bg=DARK_GREEN, fg="#D6E5DB"
        ).pack(pady=(0, 30))

        self.add_nav_button("Dashboard", self.show_dashboard)
        self.add_nav_button("Add Food", self.show_add_food)
        self.add_nav_button("Food Inventory", self.show_inventory)
        self.add_nav_button("Expiry Alerts", self.show_alerts)
        self.add_nav_button("Use First", self.show_use_first)
        self.add_nav_button("Recipe Suggestions", self.show_recipes)
        self.add_nav_button("Leftover Management", self.show_leftovers)

        tk.Frame(self.sidebar, bg=DARK_GREEN).pack(fill="both", expand=True)

        tk.Label(
            self.sidebar, text=f"Logged in: {self.current_user}",
            bg=DARK_GREEN, fg="#D6E5DB",
            font=("Arial", 9), wraplength=190
        ).pack(pady=(5, 10))

        self.add_nav_button("Logout", self.logout)

        self.content = tk.Frame(self.app_frame, bg=BG)
        self.content.pack(side="left", fill="both", expand=True)

        self.header = tk.Frame(self.content, bg=WHITE, height=65)
        self.header.pack(fill="x")
        self.header.pack_propagate(False)

        tk.Label(
            self.header, text="Welcome to Food Saver",
            font=("Arial", 17, "bold"),
            bg=WHITE, fg=GREEN
        ).pack(side="left", padx=25, pady=15)

        self.page_area = tk.Frame(self.content, bg=BG, padx=25, pady=20)
        self.page_area.pack(fill="both", expand=True)

        self.show_dashboard()

    def add_nav_button(self, label, command):
        tk.Button(
            self.sidebar, text=label, command=command,
            bg=DARK_GREEN, fg=WHITE,
            activebackground=GREEN, activeforeground=WHITE,
            font=("Arial", 10), anchor="w",
            relief="flat", cursor="hand2",
            padx=22, pady=11
        ).pack(fill="x")

    def clear_page(self, title):
        self.clear_frame(self.page_area)
        tk.Label(
            self.page_area, text=title,
            font=("Arial", 21, "bold"),
            bg=BG, fg=GREEN
        ).pack(anchor="w", pady=(0, 20))

    def make_table(self, columns, headings, height=12):
        wrapper = tk.Frame(self.page_area, bg=WHITE)
        wrapper.pack(fill="both", expand=True)

        table = ttk.Treeview(
            wrapper, columns=columns, show="headings", height=height
        )

        for column, heading in zip(columns, headings):
            table.heading(column, text=heading)
            table.column(column, width=140, anchor="center")

        scrollbar = ttk.Scrollbar(
            wrapper, orient="vertical", command=table.yview
        )
        table.configure(yscrollcommand=scrollbar.set)
        table.pack(side="left", fill="both", expand=True, padx=8, pady=8)
        scrollbar.pack(side="right", fill="y")

        return table

    # -------------------- DASHBOARD --------------------

    def show_dashboard(self):
        self.clear_page("Dashboard")

        items = load_inventory()
        today = date.today()
        expiring = 0
        expired = 0

        for item in items:
            expiry = parse_date(item.get("expiry_date", ""))
            if expiry:
                days = (expiry - today).days
                if days < 0:
                    expired += 1
                elif days <= 15:
                    expiring += 1

        cards = tk.Frame(self.page_area, bg=BG)
        cards.pack(fill="x", pady=(0, 20))

        stats = [
            ("Total Food Items", len(items), GREEN),
            ("Expiring Soon", expiring, ORANGE),
            ("Expired Items", expired, RED)
        ]

        for title, value, color in stats:
            card = tk.Frame(cards, bg=WHITE, padx=20, pady=18)
            card.pack(side="left", fill="both", expand=True, padx=(0, 12))

            tk.Label(
                card, text=title, bg=WHITE, fg=TEXT,
                font=("Arial", 10)
            ).pack(anchor="w")

            tk.Label(
                card, text=str(value), bg=WHITE, fg=color,
                font=("Arial", 25, "bold")
            ).pack(anchor="w", pady=(8, 0))

        tk.Label(
            self.page_area, text="Recent Food Inventory",
            bg=BG, fg=GREEN, font=("Arial", 14, "bold")
        ).pack(anchor="w", pady=(10, 12))

        table = self.make_table(
            ("name", "quantity", "purchase", "expiry"),
            ("Food Item", "Quantity", "Purchase Date", "Expiry Date"),
            height=9
        )

        for item in items[-10:]:
            table.insert(
                "", "end",
                values=(
                    item.get("name", ""),
                    item.get("quantity", ""),
                    display_date(item.get("purchase_date", "")),
                    display_date(item.get("expiry_date", ""))
                )
            )

    # -------------------- ADD FOOD --------------------

    def show_add_food(self):
        self.clear_page("Add Food Item")

        form = tk.Frame(self.page_area, bg=WHITE, padx=30, pady=25)
        form.pack(anchor="nw", fill="x")

        fields = [
            ("Food Name", "name"),
            ("Quantity (e.g. 2 kg, 5 pieces)", "quantity"),
            ("Purchase Date (YYYY-MM-DD)", "purchase"),
            ("Storage Duration in Days", "storage")
        ]

        self.food_entries = {}

        for label, key in fields:
            tk.Label(
                form, text=label, bg=WHITE, fg=TEXT,
                font=("Arial", 10, "bold")
            ).pack(anchor="w", pady=(8, 4))

            entry = tk.Entry(form, font=("Arial", 11), width=45)
            entry.pack(anchor="w", ipady=6)
            self.food_entries[key] = entry

        self.food_entries["purchase"].insert(
            0, date.today().strftime("%Y-%m-%d")
        )

        tk.Button(
            form, text="SAVE FOOD ITEM", command=self.save_food,
            bg=GREEN, fg=WHITE, activebackground=DARK_GREEN,
            activeforeground=WHITE, font=("Arial", 10, "bold"),
            relief="flat", cursor="hand2", padx=20, pady=10
        ).pack(anchor="w", pady=22)

    def save_food(self):
        name = self.food_entries["name"].get().strip()
        quantity = self.food_entries["quantity"].get().strip()
        purchase_text = self.food_entries["purchase"].get().strip()
        storage_text = self.food_entries["storage"].get().strip()

        if not name or not quantity or not purchase_text or not storage_text:
            messagebox.showwarning("Missing details", "Please fill in all fields.")
            return

        purchase = parse_date(purchase_text)

        if not purchase:
            messagebox.showerror(
                "Invalid date", "Enter the date as YYYY-MM-DD or DD-MM-YYYY."
            )
            return

        try:
            storage_days = int(storage_text)
            if storage_days <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid duration", "Storage days must be a positive whole number."
            )
            return

        expiry = purchase + timedelta(days=storage_days)

        items = load_inventory()
        items.append({
            "name": name,
            "quantity": quantity,
            "purchase_date": purchase.strftime("%Y-%m-%d"),
            "storage_days": storage_days,
            "expiry_date": expiry.strftime("%Y-%m-%d")
        })
        save_inventory(items)

        messagebox.showinfo(
            "Saved",
            f"{name} added successfully!\nEstimated expiry: {expiry.strftime('%d-%m-%Y')}"
        )
        self.show_dashboard()

    # -------------------- INVENTORY --------------------

    def show_inventory(self):
        self.clear_page("Food Inventory")

        table = self.make_table(
            ("number", "name", "quantity", "purchase", "storage", "expiry"),
            ("No.", "Food Item", "Quantity", "Purchase Date",
             "Storage Days", "Expiry Date")
        )

        items = load_inventory()

        for index, item in enumerate(items):
            table.insert(
                "", "end", iid=str(index),
                values=(
                    index + 1,
                    item.get("name", ""),
                    item.get("quantity", ""),
                    display_date(item.get("purchase_date", "")),
                    item.get("storage_days", ""),
                    display_date(item.get("expiry_date", ""))
                )
            )

        buttons = tk.Frame(self.page_area, bg=BG)
        buttons.pack(anchor="w", pady=15)

        tk.Button(
            buttons, text="DELETE SELECTED ITEM",
            command=lambda: self.delete_food(table),
            bg=RED, fg=WHITE, relief="flat",
            cursor="hand2", padx=15, pady=9
        ).pack(side="left")

        tk.Button(
            buttons, text="REFRESH",
            command=self.show_inventory,
            bg=GREEN, fg=WHITE, relief="flat",
            cursor="hand2", padx=15, pady=9
        ).pack(side="left", padx=10)

    def delete_food(self, table):
        selected = table.selection()

        if not selected:
            messagebox.showwarning("Select item", "Please select a food item first.")
            return

        if not messagebox.askyesno(
            "Confirm deletion", "Delete the selected food item?"
        ):
            return

        index = int(selected[0])
        items = load_inventory()

        if 0 <= index < len(items):
            deleted_name = items[index].get("name", "Food item")
            items.pop(index)
            save_inventory(items)
            messagebox.showinfo("Deleted", f"{deleted_name} was deleted.")

        self.show_inventory()

    # -------------------- EXPIRY ALERTS --------------------

    def get_expiry_items(self):
        today = date.today()
        results = []

        for item in load_inventory():
            expiry = parse_date(item.get("expiry_date", ""))
            if expiry:
                days = (expiry - today).days
                if days <= 15:
                    results.append((days, item))

        results.sort(key=lambda row: row[0])
        return results

    def show_alerts(self):
        self.clear_page("Expiry Alerts")

        tk.Label(
            self.page_area,
            text="Items that have expired or will expire within 15 days.",
            bg=BG, fg=TEXT, font=("Arial", 10)
        ).pack(anchor="w", pady=(0, 12))

        table = self.make_table(
            ("name", "quantity", "expiry", "status"),
            ("Food Item", "Quantity", "Expiry Date", "Alert")
        )

        for days, item in self.get_expiry_items():
            if days < 0:
                status = f"Expired ({abs(days)} days ago)"
            elif days == 0:
                status = "Expires today"
            else:
                status = f"Expires in {days} days"

            table.insert(
                "", "end",
                values=(
                    item.get("name", ""),
                    item.get("quantity", ""),
                    display_date(item.get("expiry_date", "")),
                    status
                )
            )

        if not self.get_expiry_items():
            tk.Label(
                self.page_area, text="No expiry alerts at the moment!",
                bg=BG, fg=GREEN, font=("Arial", 12, "bold")
            ).pack(anchor="w", pady=15)

    # -------------------- USE FIRST --------------------

    def show_use_first(self):
        self.clear_page("Use First Suggestions")

        tk.Label(
            self.page_area,
            text="Use these items first to reduce food waste.",
            bg=BG, fg=TEXT, font=("Arial", 10)
        ).pack(anchor="w", pady=(0, 12))

        table = self.make_table(
            ("name", "quantity", "expiry", "remaining"),
            ("Food Item", "Quantity", "Expiry Date", "Days Remaining")
        )

        today = date.today()
        items = []

        for item in load_inventory():
            expiry = parse_date(item.get("expiry_date", ""))
            if expiry:
                days = (expiry - today).days
                items.append((days, item))

        items.sort(key=lambda row: row[0])

        for days, item in items:
            table.insert(
                "", "end",
                values=(
                    item.get("name", ""),
                    item.get("quantity", ""),
                    display_date(item.get("expiry_date", "")),
                    "Expired" if days < 0 else f"{days} days"
                )
            )

    # -------------------- RECIPES --------------------

    def show_recipes(self):
        self.clear_page("Recipe Suggestions")

        tk.Label(
            self.page_area,
            text="Recipes based on the ingredients in your inventory.",
            bg=BG, fg=TEXT, font=("Arial", 10)
        ).pack(anchor="w", pady=(0, 15))

        recipes = {
            "Vegetable Sandwich": ["bread", "tomato", "onion", "potato"],
            "Fruit Salad": ["apple", "banana", "orange"],
            "Vegetable Pulao": ["rice", "carrot", "peas", "onion"],
            "Potato Paratha": ["potato", "flour", "onion"],
            "Banana Smoothie": ["banana", "milk", "sugar"]
        }

        available = {
            item.get("name", "").strip().lower()
            for item in load_inventory()
        }

        found = False

        for recipe, ingredients in recipes.items():
            matching = [food for food in ingredients if food in available]
            missing = [food for food in ingredients if food not in available]

            if len(matching) >= 2:
                found = True
                card = tk.Frame(
                    self.page_area, bg=WHITE, padx=18, pady=14
                )
                card.pack(fill="x", pady=6)

                tk.Label(
                    card, text=recipe, bg=WHITE, fg=GREEN,
                    font=("Arial", 13, "bold")
                ).pack(anchor="w")

                tk.Label(
                    card, text="Available: " + ", ".join(matching),
                    bg=WHITE, fg=TEXT, font=("Arial", 10)
                ).pack(anchor="w", pady=(5, 2))

                tk.Label(
                    card,
                    text="Still needed: " + (", ".join(missing) if missing else "Nothing!"),
                    bg=WHITE, fg=ORANGE, font=("Arial", 10)
                ).pack(anchor="w")

        if not found:
            tk.Label(
                self.page_area,
                text="Add more food items to receive recipe suggestions.",
                bg=BG, fg=TEXT, font=("Arial", 11)
            ).pack(anchor="w", pady=15)

    # -------------------- LEFTOVERS --------------------

    def show_leftovers(self):
        self.clear_page("Leftover Management")

        items = load_inventory()
        if not items:
            tk.Label(
                self.page_area, text="Your inventory is empty. Add food items first.",
                bg=BG, fg=TEXT, font=("Arial", 11)
            ).pack(anchor="w")
            return

        form = tk.Frame(self.page_area, bg=WHITE, padx=25, pady=25)
        form.pack(anchor="nw", fill="x")

        tk.Label(
            form, text="Select food item",
            bg=WHITE, fg=TEXT, font=("Arial", 10, "bold")
        ).pack(anchor="w")

        self.leftover_choices = [
            f"{index} - {item.get('name', 'Food')} ({item.get('quantity', '')})"
            for index, item in enumerate(items)
        ]

        self.leftover_choice = tk.StringVar()
        dropdown = ttk.Combobox(
            form, textvariable=self.leftover_choice,
            values=self.leftover_choices, state="readonly", width=42
        )
        dropdown.pack(anchor="w", pady=(5, 15))

        tk.Label(
            form, text="Quantity used (enter the remaining quantity below)",
            bg=WHITE, fg=TEXT, font=("Arial", 10, "bold")
        ).pack(anchor="w")

        self.remaining_entry = tk.Entry(form, font=("Arial", 11), width=45)
        self.remaining_entry.pack(anchor="w", pady=(5, 15), ipady=6)

        tk.Label(
            form,
            text="Example: If you had 5 apples and used 2, enter 3 apples.",
            bg=WHITE, fg=TEXT, font=("Arial", 9)
        ).pack(anchor="w")

        tk.Button(
            form, text="UPDATE QUANTITY",
            command=self.update_leftover,
            bg=GREEN, fg=WHITE, relief="flat",
            cursor="hand2", padx=18, pady=10
        ).pack(anchor="w", pady=(18, 0))

    def update_leftover(self):
        choice = self.leftover_choice.get()
        remaining = self.remaining_entry.get().strip()

        if not choice:
            messagebox.showwarning("Select item", "Please select a food item.")
            return

        if not remaining:
            messagebox.showwarning(
                "Missing quantity", "Please enter the remaining quantity."
            )
            return

        try:
            index = int(choice.split(" - ", 1)[0])
        except ValueError:
            messagebox.showerror("Error", "Please select the item again.")
            return

        items = load_inventory()

        if not 0 <= index < len(items):
            messagebox.showerror("Error", "Food item not found. Please refresh.")
            return

        items[index]["quantity"] = remaining
        save_inventory(items)

        messagebox.showinfo("Updated", "Food quantity updated successfully!")
        self.show_leftovers()


# -------------------- START APPLICATION --------------------

if __name__ == "__main__":
    root = tk.Tk()
    app = FoodSaverApp(root)
    root.mainloop()
