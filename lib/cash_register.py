#!/usr/bin/env python3

class CashRegister:

    def __init__(self, discount=0):
        self._discount = 0
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    # Validate the discount percentage
    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    # Add an item to the register
    def add_item(self, item, price, quantity=1):
        self.total += price * quantity

        for _ in range(quantity):
            self.items.append(item)

        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity
        })

    # Apply the percentage discount
    def apply_discount(self):
        if self.discount == 0:
            print("There is no discount to apply.")
        else:
            self.total *= (1 - self.discount / 100)
            print(f"After the discount, the total comes to ${self.total:g}.")

    # Void the most recent transaction
    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There are no transactions to void.")
            return

        transaction = self.previous_transactions.pop()

        item = transaction["item"]
        price = transaction["price"]
        quantity = transaction["quantity"]

        self.total -= price * quantity

        for _ in range(quantity):
            self.items.remove(item)

        if abs(self.total) < 0.000001:
            self.total = 0.0
