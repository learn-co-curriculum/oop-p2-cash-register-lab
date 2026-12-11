cat > README.md <<'EOF'
# Cash Register

## Description
A Python object-oriented cash register that simulates basic
shopping transactions.

## Features
- Add items with prices and quantities.
- Calculate the total purchase price.
- Apply percentage discounts.
- Validate discounts between 0 and 100.
- Record previous transactions.
- Void the most recent transaction.

## Technologies
- Python 3
- Pytest

## Installation
Clone the repository:

    git clone https://github.com/terecintamocheche-arch/oop-p2-cash-register-lab.git

Install the project dependencies:

    pipenv install

## Running Tests

    pipenv run pytest

## Example

    from lib.cash_register import CashRegister

    register = CashRegister(20)
    register.add_item("Book", 500, 2)
    register.apply_discount()

## Screenshot

Add a screenshot of the completed work here:

![Cash Register](screenshots/cash-register.png)

## Author
Terecinta Mocheche
EOF