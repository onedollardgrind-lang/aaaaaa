"""The products the shop sells. Prices are in cents."""

PRODUCTS = {
    "notebook": 450,
    "pen": 150,
    "backpack": 3900,
}


def get_price(product):
    """Return the price of a product, in cents."""
    if product not in PRODUCTS:
        raise ValueError(f"Unknown product: {product}")
    return PRODUCTS[product]
