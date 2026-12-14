from datetime import date


def login_streak(dates: list[date]) -> int:
    """Count consecutive login dates ending on the latest login."""
    unique_days = sorted(set(dates), reverse=True)
    if not unique_days:
        return 0

    streak = 1
    for later, earlier in zip(unique_days, unique_days[1:]):
        if (later - earlier).days != 1:
            break
        streak += 1
    return streak
