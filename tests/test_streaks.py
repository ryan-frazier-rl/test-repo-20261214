from datetime import date

from economy.streaks import login_streak


def test_streak_counts_from_latest_login():
    feb_15 = date(2026, 2, 15)
    feb_16 = date(2026, 2, 16)
    feb_12 = date(2026, 2, 12)

    assert login_streak([feb_15, feb_12, feb_16, feb_15]) == 2


def test_empty_login_history_has_no_streak():
    assert login_streak([]) == 0
