"""Calculate what an order costs. An order maps product names to quantities."""

from catalog import get_price

DISCOUNT_THRESHOLD = 5000
DISCOUNT_PERCENT = 10


def calculate_subtotal(order):
    """Add up the price of every item, in cents."""
    total = 0
    for product, quantity in order.items():
        if quantity < 1:
            raise ValueError("Quantity must be at least 1")
        total += get_price(product) * quantity
    return total


def calculate_discount(subtotal):
    """Give 10% off orders of $50 or more."""
    if subtotal >= DISCOUNT_THRESHOLD:
        return subtotal * DISCOUNT_PERCENT // 100
    return 0


def calculate_total(order):
    """Return the final price, in cents."""
    subtotal = calculate_subtotal(order)
    return subtotal - calculate_discount(subtotal)
