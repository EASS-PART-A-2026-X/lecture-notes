def total_cents(prices, discount_percent):
    """Return the basket total after a percentage discount, in integer cents."""
    return sum(prices) * discount_percent // 100
