
#!/usr/bin/env python3

class CashRegister:

  def __init__(self, discount=0):

    self._discount = 0
    self.discount = discount
    self.total = 0
    self.items = []
    self.previous_transactions = []

  @property
  def discount(self):
    """Return the current discount percentage."""
    return self._discount

  @discount.setter
  def discount(self, value):
    """Validate the discount before assigning it."""
    if type(value) is int and 0 <= value <= 100:
      self._discount = value
    else:
      print("Not valid discount")

  def add_item(self, item, price, quantity=1):
    """Add an item and update the register's total."""
    item_total = price * quantity
    self.total += item_total

    # Add the item once for each unit purchased
    self.items.extend([item] * quantity)

    transaction = {

        "item": item,
        "price": price,
        "quantity": quantity
    }

    self.previous_transactions.append(transaction)

  def apply_discount(self):

    """Apply the discount percentage to the current total."""
    if self.discount == 0 or not self.previous_transactions:
      print("There is no discount to apply.")
      return

    self.total = round(
      self.total - (self.total * self.discount/ 100), 2
    )

    print(f"After the discount, the total comes to ${self.total:g}.")

  def void_last_transaction(self):

    """Remove the most recent transaction and reverse its total."""
    if not self.previous_transactions:
      print("There is no transaction to void.")
      return

    #Retrieve and remove the most recent transaction
    transaction = self.previous_transactions.pop()

    item = transaction["item"]
    price = transaction["price"]             # Retrieving transaction details
    quantity = transaction["quantity"]

    # Reverse the transaction. Subtract from total

    self.total -= price * quantity

    # Remove the affected items, by slicing from your first item to your last item in the prevoius transaction list .i.e [-3:]  = from 3rd last item

    del self.items[-quantity:]
