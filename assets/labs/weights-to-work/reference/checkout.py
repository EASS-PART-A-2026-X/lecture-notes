def total_cents(prices, discount_percent):
    """V2: integer cents, one basket discount, half-up rounding, validation."""
    if type(prices) is not list:
        raise ValueError("prices must be a list")
    if any(type(price) is not int or price < 0 for price in prices):
        raise ValueError("each price must be a nonnegative integer")
    if type(discount_percent) is not int or not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be an integer from 0 to 100")
    numerator = sum(prices) * (100 - discount_percent)
    return (numerator + 50) // 100
