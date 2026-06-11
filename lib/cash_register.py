#!/usr/bin/env python3
"""Cash register model supporting item additions, discounts, and voids."""


class CashRegister:
    """Simulates a cash register: add items, apply discounts, void transactions."""

    def __init__(self, discount=0):
        self.discount = discount  # validated via property setter
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        """Return the current discount percentage."""
        return self._discount

    @discount.setter
    def discount(self, value):
        if not isinstance(value, int) or not 0 <= value <= 100:
            print("Not valid discount")
            self._discount = 0
        else:
            self._discount = value

    def add_item(self, item, price, quantity=1):
        """Add an item (optionally with quantity) to the register."""
        self.total += price * quantity
        self.items.extend([item] * quantity)
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        """Reduce total by the discount percentage and print the new total."""
        if self.discount == 0:
            print("There is no discount to apply.")
            return
        self.total -= self.total * (self.discount / 100)
        display = int(self.total) if self.total == int(self.total) else self.total
        print(f"After the discount, the total comes to ${display}.")

    def void_last_transaction(self):
        """Remove the most recent transaction and adjust total and items."""
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return
        last = self.previous_transactions.pop()
        self.total -= last["price"] * last["quantity"]
        for _ in range(last["quantity"]):
            self.items.remove(last["item"])
