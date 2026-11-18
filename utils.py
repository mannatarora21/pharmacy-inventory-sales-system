from datetime import datetime, date

class InvalidQuantityError(Exception):
    pass

class InsufficientStockError(Exception):
    pass

class InvalidDateError(Exception):
    pass

def get_positive_int(message):
    value = input(message).strip()
    if not value.isdigit():
        raise InvalidQuantityError("Quantity must be a whole number!")
    value = int(value)
    if value <= 0:
        raise InvalidQuantityError("Quantity must be greater than 0!")
    return value

def get_date(message):
    text = input(message).strip()
    try:
        datetime.strptime(text, "%Y-%m-%d")
    except ValueError:
        raise InvalidDateError("Date must be in YYYY-MM-DD format!")
    return text

def days_left(expiry_date):
    expiry = datetime.strptime(expiry_date, "%Y-%m-%d").date()
    return (expiry - date.today()).days
