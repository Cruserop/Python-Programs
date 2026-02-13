import time
import numpy as np
import pandas as pd

# Constants
COIN_VALUES = np.array([5, 10, 20])
SLEEP_TIME = 2
INITIAL_RESOURCES = pd.Series({"water": 500, "milk": 200, "coffee": 100})
MENU = pd.DataFrame({
    "Ingredients": [
        {"water": 200, "milk": 150, "coffee": 24},  # latte
        {"water": 50, "coffee": 18},               # espresso
        {"water": 250, "milk": 100, "coffee": 24}  # cappuccino
    ],
    "Cost": [150, 100, 200]
}, index=["latte", "espresso", "cappuccino"])


class CoffeeMenu:
    def __init__(self, menu_data):
        self.menu = menu_data

    def get_menu_item(self, coffee_name):
        return self.menu.loc[coffee_name]

    def display_menu(self):
        print("\n--- Menu ---")
        for coffee, cost in self.menu["Cost"].items():
            print(f"{coffee.capitalize()}: Rs{cost}")


class CoffeeMachine:
    def __init__(self, menu):
        self._resources = INITIAL_RESOURCES.copy()
        self._profit = 0
        self.menu = menu
        self.is_on = True

    @property
    def resources(self):
        return self._resources

    @resources.setter
    def resources(self, updated_resources):
        self._resources = updated_resources

    @property
    def profit(self):
        return self._profit

    @profit.setter
    def profit(self, value):
        self._profit = value

    def check_resources(self, order_ingredients):
        for item, amount in order_ingredients.items():
            if self._resources.get(item, 0) < amount:
                print(f"Sorry, not enough {item}.")
                return False
        return True

    def process_coins(self):
        print("Please insert coins.")
        try:
            coin_counts = np.array([
                int(input(f"How many {coin}rs coins?: ")) for coin in COIN_VALUES
            ])
            return np.sum(coin_counts * COIN_VALUES)
        except ValueError:
            print("Invalid input. Please enter valid integers.")
            return 0

    def is_payment_successful(self, money_received, cost):
        if money_received >= cost:
            change = money_received - cost
            self._profit += cost
            if change > 0:
                print(f"Here is your Rs{change} in change.")
            return True
        else:
            print("Sorry, that's not enough money. Money refunded.")
            return False

    def make_coffee(self, name, ingredients):
        for item, amount in ingredients.items():
            self._resources[item] -= amount
        print(f"Preparing your {name}... ☕")
        time.sleep(SLEEP_TIME)
        print(f"Here is your {name} ☕. Enjoy!\n")

    def generate_report(self):
        print("\n--- Current Resources ---")
        for resource, amount in self._resources.items():
            print(f"{resource.capitalize()}: {amount} units")
        print(f"Profit: Rs{self._profit}\n")

    def refill_resources(self):
        self._resources = INITIAL_RESOURCES.copy()
        print("\nAll resources refilled!")
        self.generate_report()

    def run(self):
        print("\nWelcome to the Coffee Machine!")
        print("----------------------------")
        self.menu.display_menu()

        while self.is_on:
            try:
                choice = input(
                    "\nWhat would you like? (latte/espresso/cappuccino/report/refill/off): ").lower()

                if choice == "off":
                    print("Turning off. Goodbye!")
                    self.is_on = False

                elif choice == "report":
                    self.generate_report()

                elif choice == "refill":
                    self.refill_resources()

                elif choice in self.menu.menu.index:
                    coffee = self.menu.get_menu_item(choice)
                    ingredients = coffee["Ingredients"]
                    cost = coffee["Cost"]

                    if self.check_resources(ingredients):
                        print(f"\nThe cost of {choice} is Rs{cost}.")
                        payment = self.process_coins()

                        if self.is_payment_successful(payment, cost):
                            self.make_coffee(choice, ingredients)
                else:
                    print("Invalid option. Please try again.")

            except KeyboardInterrupt:
                print("\n\nShutdown requested. Exiting...")
                self.is_on = False
            except Exception as e:
                print(f"Unexpected error: {e}. Try again.")


if __name__ == "__main__":  # <-- Fix: was _main_
    menu = CoffeeMenu(MENU)
    machine = CoffeeMachine(menu)
    machine.run()
