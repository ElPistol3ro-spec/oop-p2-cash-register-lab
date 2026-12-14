#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0): # Initialize the CashRegister with an optional discount
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self): # Getter for the discount property
        return self._discount

    @discount.setter
    def discount(self, value): # Setter for the discount property with validation
        if type(value) is int and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1): # Add an item to the cash register with its price and quantity
        self.total += price * quantity
        self.items.extend([item] * quantity)
        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity
        })

    def apply_discount(self): # Apply the discount to the total if a discount is set
        if not self.discount:
            print("There is no discount to apply.")
            return
        self.total -= self.total * (self.discount / 100)
        print(f"After the discount, the total comes to ${self.total:g}.")

    def void_last_transaction(self): # Void the last transaction, removing its effect from the total and items list
        if not self.previous_transactions:
            print("There are no transactions to void.")
            return
        last_tx = self.previous_transactions.pop()
        self.total -= last_tx["price"] * last_tx["quantity"]
        for _ in range(last_tx["quantity"]):
            if last_tx["item"] in self.items:
                self.items.remove(last_tx["item"])