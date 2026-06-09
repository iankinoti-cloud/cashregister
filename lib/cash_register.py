#!/usr/bin/env python3
"""Cash register model supporting item additions, discounts, and voids."""


class CashRegister:
    """Simulates a cash register: add items, apply discounts, void transactions."""

    def __init__(self, discount=0):
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []
