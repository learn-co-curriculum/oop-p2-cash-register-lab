#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        self._discount = 0              # safe default if the input is invalid
        self.discount = discount        # goes through the validating setter
        self.total = 0
        self.items = []
        self.previous_transactions = []

    # ---- discount property ----
    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        # bool is a subclass of int, so rule it out explicitly
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    # ---- methods ----
    def add_item(self, item, price, quantity=1):
        self.total = round(self.total + price * quantity, 2)
        self.items.extend([item] * quantity)
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        if self.discount == 0:
            print("There is no discount to apply.")
            return
        self.total = round(self.total * (100 - self.discount) / 100, 2)
        shown = int(self.total) if self.total == int(self.total) else self.total
        print(f"After the discount, the total comes to ${shown}.")

    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There are no transactions to void.")
            return
        last = self.previous_transactions.pop()
        self.total = round(self.total - last["price"] * last["quantity"], 2)
        self.items = self.items[: len(self.items) - last["quantity"]]
