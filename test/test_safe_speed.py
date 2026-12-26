"""SafeSpeedCalculator のテスト."""
import pytest

from curve_speed.safe_speed import SafeSpeedCalculator


def test_limit_on_dry_road():
    assert SafeSpeedCalculator(0.7).limit_kmh(50) == pytest.approx(66.7, abs=0.1)


def test_rain_changes_result():
    assert SafeSpeedCalculator(0.7).judge(60, 50) == '注意'
    assert SafeSpeedCalculator(0.4).judge(60, 50) == '危険'


def test_stopped_car_is_safe():
    assert SafeSpeedCalculator().judge(0, 50) == '安全'


@pytest.mark.parametrize('radius', [0, -10])
def test_bad_radius_is_error(radius):
    with pytest.raises(ValueError):
        SafeSpeedCalculator().limit_kmh(radius)


def test_negative_speed_is_error():
    with pytest.raises(ValueError):
        SafeSpeedCalculator().judge(-1, 50)


def test_very_large_radius_is_safe():
    assert SafeSpeedCalculator().judge(100, 1e9) == '安全'
