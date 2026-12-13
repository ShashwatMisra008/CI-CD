def calculate_bill(price: float, quantity: int) -> float:
    if price < 0 or quantity < 0:
        raise ValueError("Price and quantity must be non-negative")
    return price * quantity


def check_customer(age: int) -> str:
    if age < 0:
        raise ValueError("Age cannot be negative")
    return "Eligible" if age >= 18 else "Not Eligible"


def discounted_price(price: float, discount: float) -> float:
    if price < 0:
        raise ValueError("Price cannot be negative")
    if not 0 <= discount <= 100:
        raise ValueError("Discount must be between 0 and 100")
    return price - (price * discount / 100)


def calculate_final_price(price: float, age: int) -> float:
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age > 60:
        return discounted_price(price, 20)
    return float(price)