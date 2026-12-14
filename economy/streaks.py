from datetime import date, datetime, timezone, tzinfo


def login_streak(dates: list[date], player_timezone: tzinfo = timezone.utc) -> int:
    """Count consecutive login dates in the player's timezone."""
    local_days = set()
    for login in dates:
        if isinstance(login, datetime):
            if login.utcoffset() is None:
                raise ValueError("login timestamps must include a timezone")
            login = login.astimezone(player_timezone).date()
        local_days.add(login)

    unique_days = sorted(local_days, reverse=True)
    if not unique_days:
        return 0

    streak = 1
    for later, earlier in zip(unique_days, unique_days[1:]):
        if (later - earlier).days != 1:
            break
        streak += 1
    return streak
