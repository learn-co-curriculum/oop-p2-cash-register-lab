# Cash Register Application

## Overview

The Cash Register Application is a Python Object-Oriented Programming (OOP) project that simulates basic cash register operations.

It allows a cashier to add items to a transaction, calculate the total cost, apply percentage discounts, and reverse the most recent transaction.

The project demonstrates the use of Python classes, objects, instance attributes, methods, properties, lists, and dictionaries.

## Features

The `CashRegister` class provides the following functionality:

- **Initialize a cash register:** Creates a register with a default discount of 0%, a total of zero, and empty item and transaction lists.
- **Discount validation:** Accepts discount values from 0 to 100. Invalid values display an error message.
- **Add items:** Adds products and their prices to the register.
- **Quantity support:** Allows multiple quantities of the same item to be added in one operation.
- **Calculate running total:** Automatically updates the total whenever new items are added.
- **Apply discounts:** Calculates and deducts the specified percentage discount from the total.
- **Track items:** Maintains a list of all items added, including repeated items.
- **Record transactions:** Stores transaction details, including the item name, price, and quantity.
- **Void transactions:** Removes the most recently recorded transaction and reverses its cost.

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
├── .python-version
├── Pipfile
├── Pipfile.lock
├── pytest.ini
├── README.md
└── LICENSE.md
```

## Technologies Used

- Python 3.8.13
- Object-Oriented Programming (OOP)
- Pipenv for virtual environment and dependency management
- Pytest for automated testing
- Git and GitHub for version control

## Getting Started

### Prerequisites

Make sure you have the following installed:

- Python 3.8.13
- Pipenv
- Git

### Installation

1. Clone the repository:

```bash
git clone git@github.com:Honorine01/oop-p2-cash-register-lab.git
```

2. Navigate into the project directory:

```bash
cd oop-p2-cash-register-lab
```

3. Install the project dependencies:

```bash
pipenv install
```

4. Activate the virtual environment:

```bash
pipenv shell
```

## Running the Tests

The project uses Pytest to verify the functionality of the `CashRegister` class.

Run the complete test suite with:

```bash
pytest -v lib/testing/cash_register_test.py
```

The implementation successfully passes all 14 tests.

## Learning Objectives

This project demonstrates practical application of:

- Defining Python classes and creating objects.
- Initializing objects using constructors (`__init__`).
- Managing instance attributes.
- Using properties and setters for data validation.
- Creating and calling instance methods.
- Working with lists and dictionaries.
- Performing calculations and updating object state.
- Managing transactions and reversing operations.
- Writing and running automated tests.

## Author

Honorine Kosgei

## License

This project is licensed under the terms provided in the `LICENSE.md` file.