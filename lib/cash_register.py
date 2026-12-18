
# cash_register.py

class CashRegister:
    def __init__(self, discount=0):
        self._discount = 0
        self.discount = discount  # goes through the setter for validation
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        # Discount must be an integer between 0 and 100 inclusive
        if isinstance(value, int) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        # Increase the total by price for each unit
        self.total += price * quantity
        # Add the item to the items list once per unit
        self.items.extend([item] * quantity)
        # Record the transaction so it can be voided later
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        # Take the discount percentage off the total
        if self.discount == 0:
            print("There is no discount to apply.")
            return
        self.total -= self.total * self.discount / 100

    def void_last_transaction(self):
        # Nothing to void if there are no transactions
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return
        last = self.previous_transactions.pop()
        # Reverse the price and remove the items that were added
        self.total -= last["price"] * last["quantity"]
        for _ in range(last["quantity"]):
            self.items.pop()