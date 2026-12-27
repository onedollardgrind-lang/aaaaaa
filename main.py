"""Run the sample shop: python main.py"""

from orders import calculate_total


def format_price(cents):
    """Turn cents into a price such as $12.50."""
    return f"${cents / 100:.2f}"


def print_receipt(order):
    """Print each item, then the total."""
    for product, quantity in order.items():
        print(f"{quantity} x {product}")
    print(f"Total: {format_price(calculate_total(order))}")


if __name__ == "__main__":
    print_receipt({"backpack": 1, "notebook": 2, "pen": 4})
