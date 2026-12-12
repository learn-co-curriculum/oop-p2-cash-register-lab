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
    '''Getter method'''
    return self._discount

  @discount.setter
  def discount(self, value):
    '''Setter Method'''
    if type(value) is int and 0 <= value <= 100:
      self._discount = value

    else:
      print("Not valid discount")  
    

  def add_item(self, item, price, quantity):
    self.total += price * quantity
    self.items.append(item)
    self.previous_transactions.append({
        "item": item,
        "price": price,
        "quantity": quantity
      })

  def apply_discount(self):
      if self.previous_transactions:
        self.total = self.total * (1 - self.discount / 100)
      else:
        print("There is no discount to apply.")

  def void_last_transaction(self):
    if self.previous_transactions:

      transaction = self.previous_transactions.pop()

      item = transaction["item"]
      price = transaction["price"]
      quantity = transaction["quantity"]

      self.total -= price * quantity
      self.items.remove(item)

    else:
      print("There is no transaction to void.")

register = CashRegister(20)

#Initial values
register = CashRegister(20)

print("Discount:", register.discount)
print("Initial total:", register.total)
print("Initial items:", register.items)
print("Initial transactions:", register.previous_transactions)


#Add items
register.add_item("Milk", 60, 2)
register.add_item("Bread", 70, 1)

print("\nAfter adding items:")
print("Total:", register.total)
print("Items:", register.items)
print("Transactions:", register.previous_transactions)


#Apply discount
register.apply_discount()

print("\nAfter applying discount:")
print("Total:", register.total)


#Void last transaction
register = CashRegister(20)

register.add_item("Milk", 60, 2)
register.add_item("Bread", 70, 1)

register.void_last_transaction()

print("\nAfter voiding last transaction:")
print("Total:", register.total)
print("Items:", register.items)
 
register.discount = 150

 
new_register = CashRegister()

print("\nDefault discount:", new_register.discount)