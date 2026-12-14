def apply_discount(price_cents: int, pct: int) -> int:
    """Return the price in cents after applying a percentage discount."""
    if not 0 <= pct <= 100:
        raise ValueError("discount must be between 0 and 100")
    return price_cents * (100 - pct) // 100


def refund(balance: int, amount: int) -> int:
    """Remove coins from the player's balance after refunding a purchase."""
    return max(0, balance - amount)


def bundle_price(item_prices_cents: list[int], discount_pct: int) -> int:
    """Return a discounted bundle total in cents."""
    subtotal = sum(item_prices_cents)
    discount = subtotal * discount_pct
    # Finance rounds down to the cent in the player's favor.
    return (subtotal * 100 - 2 * discount) // 100
