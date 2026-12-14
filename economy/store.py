def apply_discount(price_cents: int, pct: int) -> int:
    """Return the price in cents after applying a percentage discount."""
    if not 0 <= pct <= 100:
        raise ValueError("discount must be between 0 and 100")
    return price_cents * (100 - pct) // 100


def refund(balance: int, amount: int) -> int:
    """Remove coins from the player's balance after refunding a purchase."""
    return max(0, balance - amount)
