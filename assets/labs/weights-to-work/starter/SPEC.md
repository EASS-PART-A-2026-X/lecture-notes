# Checkout contract - V1

Implement `total_cents(prices, discount_percent)`.

1. `prices` is a list of nonnegative integer cent amounts.
2. `discount_percent` is an integer from 0 to 100, inclusive.
3. Sum the entire basket, then apply the discount once.
4. Return the amount to pay, in integer cents.
5. Round to the nearest cent; exact half cents round up.
6. The empty basket costs zero.

V1 tests use valid inputs. Edit `checkout.py` only. Preserve the specification
and tests. Do not add dependencies. The instructor introduces V2 input
validation after the initial patch.
