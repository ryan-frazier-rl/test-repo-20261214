from economy.rewards import daily_chest_coins


def test_a_longer_streak_increases_the_standard_reward():
    first_day = daily_chest_coins(base=1000, streak=1, is_vip=False)
    full_week = daily_chest_coins(base=1000, streak=7, is_vip=False)

    assert 0 < first_day < full_week


def test_multiplier_caps_at_ten_days():
    assert daily_chest_coins(1000, 10, False) == daily_chest_coins(1000, 25, False)


def test_vip_receives_more_coins():
    assert daily_chest_coins(1000, 7, True) > daily_chest_coins(1000, 7, False)
