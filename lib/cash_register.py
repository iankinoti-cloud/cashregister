#!/usr/bin/env python3
"""Cash register model supporting item additions, discounts, and voids."""


class CashRegister:
    """Simulates a cash register: add items, apply discounts, void transactions."""

    def __init__(self, discount=0):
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
        if not isinstance(value, int) or not 0 <= value <= 100:
            print("Not valid discount")
            self._discount = 0
        else:
            self._discount = value

    def add_item(self, item, price, quantity=1):
        """Add an item to the register."""
        self.total += price * quantity
        self.items.extend([item] * quantity)
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )
