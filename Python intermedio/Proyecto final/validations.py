from math import isfinite
from datetime import datetime, date

def validate_amount(amount, movement_type):
    movement_type = validate_movement_type(movement_type)
    if isinstance(amount, bool):
        raise ValueError("The value is incorrect")

    try:
        check_amount = float(amount)

    except (ValueError, TypeError):
        raise ValueError("The amount is incorrect")

    if not isfinite(check_amount):
        raise ValueError("The amount must be a finite value")

    if movement_type == "income" and check_amount <= 0:
        raise ValueError("Income must be greater than 0")
    if movement_type == "expense" and check_amount >= 0:
        raise ValueError("Expense must be less than 0")
    return check_amount


def validate_title(title):
    if not isinstance(title, str):
        raise ValueError("The title is incorrect")

    if not title.strip():
        raise ValueError("You should place a title")

    return title.strip()


def validate_category(category):
    if not isinstance(category, str):
        raise ValueError("The category is incorrect")

    if not category.strip():
        raise ValueError("You should place a category")

    return category.strip()


def validate_movement_type(movement_type):
    if not isinstance(movement_type, str):
        raise ValueError("You should place a string")

    if movement_type.lower() not in ["income", "expense"]:
        raise ValueError("Only income or expense are allowed")

    return movement_type.lower()


def validate_date(movement_date):
    if not isinstance(movement_date, str):
        raise ValueError("The date must be a string")

    try:
        check_date = datetime.strptime(movement_date, "%d/%m/%Y")

    except ValueError:
        raise ValueError("Date incorrect. It must be (dd/mm/yyyy)")

    if check_date.date() > date.today():
        raise ValueError("The date can´t be in the future")
    return check_date.date()