def _streak_multiplier_pct(streak: int) -> int:
    return 100 + 10 * min(streak, 10)


def daily_chest_coins(base: int, streak: int, is_vip: bool) -> int:
    """Return the daily chest reward in whole coins."""
    streak_coins = base * _streak_multiplier_pct(streak) // 1000
    vip_bonus = base // 5 if is_vip else 0
    return streak_coins + vip_bonus
