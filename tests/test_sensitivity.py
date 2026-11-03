import pytest

from waterwise.sensitivity import water_use_sensitivity


def test_default_sensitivity_range():
    result = water_use_sensitivity(
        area_ft2=1000,
        central_depth_inches=0.5,
        events_per_week=3,
        weeks=4,
    )

    assert result["low_gallons"] == pytest.approx(2990.4)
    assert result["central_gallons"] == pytest.approx(3738.0)
    assert result["high_gallons"] == pytest.approx(4485.6)


def test_zero_variation():
    result = water_use_sensitivity(
        area_ft2=1000,
        central_depth_inches=0.5,
        events_per_week=3,
        weeks=4,
        variation=0,
    )

    assert result["low_gallons"] == pytest.approx(3738.0)
    assert result["central_gallons"] == pytest.approx(3738.0)
    assert result["high_gallons"] == pytest.approx(3738.0)


def test_custom_ten_percent_variation():
    result = water_use_sensitivity(
        area_ft2=1000,
        central_depth_inches=0.5,
        events_per_week=3,
        weeks=4,
        variation=0.10,
    )

    assert result["low_gallons"] == pytest.approx(3364.2)
    assert result["central_gallons"] == pytest.approx(3738.0)
    assert result["high_gallons"] == pytest.approx(4111.8)


def test_negative_variation_rejected():
    with pytest.raises(ValueError):
        water_use_sensitivity(
            area_ft2=1000,
            central_depth_inches=0.5,
            events_per_week=3,
            weeks=4,
            variation=-0.1,
        )


def test_variation_above_one_rejected():
    with pytest.raises(ValueError):
        water_use_sensitivity(
            area_ft2=1000,
            central_depth_inches=0.5,
            events_per_week=3,
            weeks=4,
            variation=1.1,
        )


def test_boolean_variation_rejected():
    with pytest.raises(TypeError):
        water_use_sensitivity(
            area_ft2=1000,
            central_depth_inches=0.5,
            events_per_week=3,
            weeks=4,
            variation=True,
        )