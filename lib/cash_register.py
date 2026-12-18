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
