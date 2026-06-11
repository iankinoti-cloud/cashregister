# Object Oriented Programming (OOP) Part 2 - Cash Register Lab

A Python implementation of a cash register object that models adding items, applying percentage discounts, and voiding transactions — built with OOP principles including properties and encapsulation.

## Tools & Resources

* [GitHub Repo](https://github.com/iankinoti-cloud/cashregister)
* [Python Classes](https://docs.python.org/3/tutorial/classes.html)
* [makeareadme.com](https://makeareadme.com)

---

## About the Project

This lab models an e-commerce cash register using a single `CashRegister` class. It demonstrates:

- **Encapsulation** — discount validation is handled by a property setter
- **State management** — the register tracks a running total, an item list, and a full transaction history
- **Reversible operations** — any transaction can be undone with `void_last_transaction()`

---

## Class Design

### Attributes

| Attribute | Type | Default | Description |
|---|---|---|---|
| `discount` | `int` | `0` | Percentage discount (0–100) |
| `total` | `float` | `0` | Running price total |
| `items` | `list` | `[]` | Flat list of item names (repeated for quantity) |
| `previous_transactions` | `list` | `[]` | History of `{item, price, quantity}` dicts |

### Methods

#### `add_item(item, price, quantity=1)`

Adds an item to the register.

```python
register = CashRegister()
register.add_item("eggs", 0.98)         # total → 0.98
register.add_item("book", 5.00, 3)      # total → 15.98
```

- Adds `price × quantity` to `total`
- Appends `item` once per unit to `items`
- Records `{item, price, quantity}` in `previous_transactions`

#### `apply_discount()`

Applies the percentage discount to the current total.

```python
register = CashRegister(20)             # 20% discount
register.add_item("macbook air", 1000)
register.apply_discount()
# → "After the discount, the total comes to $800."
```

- Prints a confirmation message with the new total
- If `discount` is `0`, prints `"There is no discount to apply."`

#### `void_last_transaction()`

Reverses the most recent `add_item` call.

```python
register.add_item("apple", 0.99)
register.add_item("tomato", 1.76)
register.void_last_transaction()        # removes tomato, total → 0.99
```

- Subtracts the transaction's `price × quantity` from `total`
- Removes the item(s) from `items`
- If no transactions exist, prints `"There is no transaction to void."`

### Property: `discount`

```python
register.discount = 20    # valid   → sets discount to 20
register.discount = 150   # invalid → prints "Not valid discount", stays 0
register.discount = "20"  # invalid → prints "Not valid discount", stays 0
```

Must be an integer between 0 and 100 (inclusive).

---

## Getting Started

### Prerequisites

- Python 3.8+
- [pipenv](https://pipenv.pypa.io/)

### Installation

```bash
git clone https://github.com/iankinoti-cloud/cashregister.git
cd cashregister
pipenv install
```

### Running Tests

```bash
pipenv run pytest
```

Expected output: **14 passed**

```
CashRegister in cash_register.py takes one optional argument, a discount, on initialization. PASSED
CashRegister in cash_register.py sets an instance variable total to zero on initialization. PASSED
CashRegister in cash_register.py sets an instance variable items to empty list on initialization. PASSED
CashRegister in cash_register.py accepts a title and a price and increases the total. PASSED
CashRegister in cash_register.py also accepts an optional quantity. PASSED
CashRegister in cash_register.py doesn't forget about the previous total PASSED
CashRegister in cash_register.py applies the discount to the total price. PASSED
CashRegister in cash_register.py prints success message with updated total PASSED
CashRegister in cash_register.py reduces the total PASSED
CashRegister in cash_register.py prints a string error message that there is no discount to apply PASSED
CashRegister in cash_register.py returns an array containing all items that have been added PASSED
CashRegister in cash_register.py returns an array containing all items that have been added, including multiples PASSED
CashRegister in cash_register.py subtracts the last item from the total PASSED
CashRegister in cash_register.py returns the total to 0.0 if all items have been removed PASSED
```

---

## Usage Example

```python
from cash_register import CashRegister

# Create a register with a 10% discount
register = CashRegister(10)

register.add_item("Lucky Charms", 4.50)
register.add_item("Ritz Crackers", 5.00)
register.add_item("Peanut Butter Cups", 2.50, 2)
print(register.total)          # 14.5
print(register.items)          # ['Lucky Charms', 'Ritz Crackers', 'Peanut Butter Cups', 'Peanut Butter Cups']

register.apply_discount()
# → "After the discount, the total comes to $13.05."

register.void_last_transaction()   # removes the discount record
print(register.total)              # adjusted after void
```

---

## Project Structure

```
cashregister/
├── lib/
│   ├── cash_register.py          # CashRegister class
│   └── testing/
│       ├── cash_register_test.py # pytest test suite (14 tests)
│       └── conftest.py           # custom pytest node IDs
├── Pipfile
├── Pipfile.lock
├── pytest.ini
└── README.md
```

---

## Submission

1. Add changes: `git add .`
2. Commit: `git commit -m "feat: implement CashRegister class"`
3. Push: `git push origin main`
4. Submit via **Load Lab: Object Oriented Programming (OOP)- Part 2- Cash Register** in Canvas → CodeGrade.

For CodeGrade setup: [Getting Started in Canvas](https://help.codegrade.com/for-students/getting-started/getting-started-in-canvas).
