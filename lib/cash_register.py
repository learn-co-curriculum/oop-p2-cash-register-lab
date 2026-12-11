
cat > lib/cash_register.py <<'PY'
#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        self._discount = 0
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    # Validate the discount whenever it is assigned.
    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    # Add an item and record the transaction.
    def add_item(self, item, price, quantity=1):
        transaction = {
            "item": item,
            "price": price,
            "quantity": quantity
        }

        self.total += price * quantity
        self.items.extend([item] * quantity)
        self.previous_transactions.append(transaction)

    # Apply the percentage discount to the register total.
    def apply_discount(self):
        if self.discount == 0:
            print("There is no discount to apply.")
            return

        self.total -= self.total * (self.discount / 100)
        print(f"After the discount, the total comes to ${self.total:g}.")

    # Cancel the most recently added transaction.
    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        transaction = self.previous_transactions.pop()

        self.total -= transaction["price"] * transaction["quantity"]

        quantity = transaction["quantity"]
        if quantity:
            del self.items[-quantity:]
PY
