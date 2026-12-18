#!/usr/bin/env python3

class CashRegister:
    """A cash register for an e-commerce site."""

    def __init__(self, discount=0):
        # Starts at 0 so the attribute exists even if the given value is invalid
        self._discount = 0
        # Goes through the setter below, so the value is validated here too
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        """Percentage off the total (20 means 20% off)."""
        return self._discount

    @discount.setter
    def discount(self, value):
        if isinstance(value, int) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        # round() avoids float errors such as 0.30000000000000004
        self.total = round(self.total + price * quantity, 2)
        self.items.extend([item] * quantity)
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        if self.discount == 0 or len(self.previous_transactions) == 0:
            print("There is no discount to apply.")
            return

        self.total = round(self.total * (100 - self.discount) / 100, 2)

        # Show whole dollars without ".0" (800, not 800.0)
        if self.total == int(self.total):
            shown_total = int(self.total)
        else:
            shown_total = self.total
        print(f"After the discount, the total comes to ${shown_total}.")

    def void_last_transaction(self):
        if len(self.previous_transactions) == 0:
            print("There is no transaction to void.")
            return

        last_transaction = self.previous_transactions.pop()
        cost = last_transaction["price"] * last_transaction["quantity"]
        self.total = round(self.total - cost, 2)

        for _ in range(last_transaction["quantity"]):
            self.items.pop()
