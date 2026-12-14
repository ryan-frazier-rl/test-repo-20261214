def daily_chest_coins(base: int, streak: int, is_vip: bool) -> int:
    """Return the daily chest reward in whole coins."""
    multiplier_pct = 100 + 10 * min(streak, 10)
    streak_coins = base * multiplier_pct // 100
    vip_bonus = base // 5 if is_vip else 0
    return streak_coins + vip_bonus
