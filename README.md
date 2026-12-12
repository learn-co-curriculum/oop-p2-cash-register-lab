# Object Oriented Programming (OOP) Part 2 - Cash Register Lab

## Project Overview

This project involves building a Cash Register application using Python Object-Oriented Programming (OOP).

The application simulates basic cash register operations for an e-commerce system, including adding items, calculating totals, applying discounts, tracking transactions and voiding previous transactions.

## Tools and Resources

- [GitHub Repository](https://github.com/learn-co-curriculum/oop-p2-cash-register-lab)
- [Python Classes Documentation](https://docs.python.org/3/tutorial/classes.html)

## Technologies Used

- Python 3
- Pytest
- Pipenv
- Git and GitHub

## Project Setup

### 1. Fork and Clone the Repository

Fork the original repository to your GitHub account, then clone your fork:

```bash
git clone https://github.com/castrox808/oop-p2-cash-register-lab.git
```

Navigate into the project directory:

```bash
cd oop-p2-cash-register-lab
```

### 2. Install Dependencies

Install the required dependencies:

```bash
pipenv install
```

Activate the virtual environment:

```bash
pipenv shell
```

## Application Features

The Cash Register application provides the following functionality:

- **Discount Management:** Initializes a discount of 0 by default and validates discount values to ensure they are integers between 0 and 100.
- **Add Items:** Adds products with their names, prices and quantities.
- **Calculate Total:** Automatically updates the total price whenever items are added.
- **Apply Discounts:** Calculates and applies percentage discounts to the total price.
- **Transaction History:** Stores previous transactions, including item names, prices and quantities.
- **Void Transactions:** Removes the most recently added transaction and updates the items list and total price.

## CashRegister Class

The application uses a `CashRegister` class defined in `lib/cash_register.py`.

### Attributes

| Attribute | Description |
|---|---|
| `discount` | Percentage discount applied to the total. |
| `total` | Current total price of all items. |
| `items` | List containing all items added to the register. |
| `previous_transactions` | List containing records of previous transactions. |

### Methods

| Method | Description |
|---|---|
| `add_item(item, price, quantity=1)` | Adds an item, updates the total and records the transaction. |
| `apply_discount()` | Applies the configured percentage discount to the total. |
| `void_last_transaction()` | Removes the most recent transaction and updates the total and items list. |

## Example Usage

```python
from cash_register import CashRegister

# Create a cash register with a 20% discount
register = CashRegister(20)

# Add items
register.add_item("Milk", 100, 2)
register.add_item("Bread", 50, 1)

# Display items and total
print(register.items)
print(register.total)

# Apply discount
register.apply_discount()

# Void the last transaction
register.void_last_transaction()

# Display updated information
print(register.items)
print(register.total)
```

## Running Tests

The project uses Pytest to verify that the CashRegister class works correctly.

Run all tests using:

```bash
pipenv run pytest
```

To see detailed test results:

```bash
pipenv run pytest -v
```

The tests cover:

- Discount initialization.
- Total initialization.
- Items initialization.
- Adding individual items.
- Adding multiple quantities.
- Adding multiple items.
- Applying discounts.
- Discount success messages.
- Handling cases where no discount is available.
- Tracking items in the items list.
- Voiding the last transaction.

## Project Structure

```text
oop-p2-cash-register-lab/
│
├── lib/
│   ├── cash_register.py
│   └── testing/
│       ├── cash_register_test.py
│       └── conftest.py
│
├── CONTRIBUTING.md
├── LICENSE.md
├── Pipfile
├── Pipfile.lock
├── README.md
└── pytest.ini
```

## Screenshot

### Cash Register Test Results

The screenshot below shows the automated test results for the Cash Register implementation.

![Cash Register Test Results](screenshots/cash-register-tests.png)

## Version Control

Git and GitHub are used to manage the project.

The development process includes:

1. Creating a feature branch.
2. Implementing the CashRegister class.
3. Testing the application.
4. Committing and pushing changes.
5. Creating a Pull Request.
6. Merging the completed feature into the main branch.

## Author

Irvine Gitau