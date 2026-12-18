#!/usr/bin/env python3

class CashRegister:
    """A cash register for an e-commerce site."""

    def __init__(self, discount=0):
        # discount is a percentage off the total (20 means 20% off).
        # Start at 0 so the attribute always exists,
        # even if the value we are given is invalid
        self._discount = 0

        # This goes through the discount setter below,
        # so the value is checked when the register is created too
        self.discount = discount

        # The running total of everything added so far
        self.total = 0

        # One entry per item copy, e.g. ["eggs", "eggs", "tomato"]
        self.items = []

        # One record per add_item call, so a purchase can be voided later
        self.previous_transactions = []

    # The @property decorator lets us read register.discount like a normal attribute
    @property
    def discount(self):
        return self._discount

    # The setter runs every time we write register.discount = something
    @discount.setter
    def discount(self, value):
        # Must be a whole number from 0 to 100 inclusive
        if isinstance(value, int) and 0 <= value <= 100:
            self._discount = value
        else:
            # Keep the old discount and print the message the lab asks for
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        # Add the cost of every copy to the total.
        # round(..., 2) keeps money tidy and avoids float errors like 0.30000000000000004
        self.total = round(self.total + price * quantity, 2)

        # Add the item name once for each copy bought
        self.items.extend([item] * quantity)

        # Remember this purchase so void_last_transaction can undo it
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        # Nothing to do if the discount is 0 or nothing has been bought yet
        if self.discount == 0 or len(self.previous_transactions) == 0:
            print("There is no discount to apply.")
            return

        # A 20% discount means the customer pays 80% of the total
        self.total = round(self.total * (100 - self.discount) / 100, 2)

        # Show whole dollars without ".0" (800 instead of 800.0)
        if self.total == int(self.total):
            shown_total = int(self.total)
        else:
            shown_total = self.total
        print(f"After the discount, the total comes to ${shown_total}.")

    def void_last_transaction(self):
        # Nothing to undo if no purchases have been made
        if len(self.previous_transactions) == 0:
            print("There is no transaction to void.")
            return

        # pop() removes the last transaction and gives it back to us
        last_transaction = self.previous_transactions.pop()

        # Take the cost of that purchase off the total
        cost = last_transaction["price"] * last_transaction["quantity"]
        self.total = round(self.total - cost, 2)

        # Remove that purchase's item copies from the end of the items list
        for _ in range(last_transaction["quantity"]):
            self.items.pop()
