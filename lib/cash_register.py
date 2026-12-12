#!/usr/bin/env python3

class CashRegister:
  def __init__(self,discount = 0):
    self.discount = discount
    self.total = 0
    self.items = []
    self.previous_transactions = []

  def add_item(self,item, price,quantity= 1):
    self.total += price * quantity
    self.items.extend([item] * quantity)
    self.previous_transactions.append({
     "item": item,
     "price":price,
     "quantity":quantity
  })

  def apply_discount(self):
    if self.discount > 0:
       self.total -= self.total * self.discount /100
       print(f"After the discount, the total comes to ${self.total:.0f}.")
    else:
      print("There is no discount to apply.")

  def void_last_transaction(self):
       if self.previous_transactions:
          transaction = self.previous_transactions.pop()

          amount = transaction["price"] * transaction["quantity"]
          self.total -= amount

          for _ in range(transaction["quantity"]):
             self.items.pop()
