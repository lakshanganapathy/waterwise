import pytest

from waterwise.calculations import (
    calculate_water_use,
    compare_scenarios,
)


def test_typical_baseline():
    result = calculate_water_use(
        area_ft2=1000,
        depth_inches=0.5,
        events_per_week=3,
        weeks=4,
    )

    assert result == pytest.approx(3738.0)


def test_reduced_frequency_scenario():
    result = compare_scenarios(
        area_ft2=1000,
        baseline_depth_inches=0.5,
        baseline_events_per_week=3,
        scenario_depth_inches=0.5,
        scenario_events_per_week=2,
        weeks=4,
    )

    assert result["baseline_gallons"] == pytest.approx(
        3738.0
    )

    assert result["scenario_gallons"] == pytest.approx(
        2492.0
    )

    assert result[
        "modeled_difference_gallons"
    ] == pytest.approx(1246.0)

    assert result[
        "percentage_change"
    ] == pytest.approx(33.3333333333)


def test_identical_scenario_has_zero_difference():
    result = compare_scenarios(
        area_ft2=1000,
        baseline_depth_inches=0.5,
        baseline_events_per_week=3,
        scenario_depth_inches=0.5,
        scenario_events_per_week=3,
        weeks=4,
    )

    assert result[
        "modeled_difference_gallons"
    ] == pytest.approx(0.0)

    assert result[
        "percentage_change"
    ] == pytest.approx(0.0)


def test_scenario_can_use_more_water():
    result = compare_scenarios(
        area_ft2=1000,
        baseline_depth_inches=0.5,
        baseline_events_per_week=2,
        scenario_depth_inches=0.5,
        scenario_events_per_week=3,
        weeks=4,
    )

    assert result[
        "modeled_difference_gallons"
    ] < 0

    assert result[
        "percentage_change"
    ] < 0


def test_zero_baseline_has_no_percentage_change():
    result = compare_scenarios(
        area_ft2=1000,
        baseline_depth_inches=0.5,
        baseline_events_per_week=0,
        scenario_depth_inches=0.5,
        scenario_events_per_week=2,
        weeks=4,
    )

    assert result["baseline_gallons"] == 0.0
    assert result["percentage_change"] is None


def test_negative_area_rejected():
    with pytest.raises(ValueError):
        calculate_water_use(
            area_ft2=-100,
            depth_inches=0.5,
            events_per_week=3,
            weeks=4,
        )


def test_frequency_above_limit_rejected():
    with pytest.raises(ValueError):
        calculate_water_use(
            area_ft2=1000,
            depth_inches=0.5,
            events_per_week=15,
            weeks=4,
        )


def test_zero_area_is_valid():
    result = calculate_water_use(
        area_ft2=0,
        depth_inches=0.5,
        events_per_week=3,
        weeks=4,
    )

    assert result == 0.0


def test_boolean_input_rejected():
    with pytest.raises(TypeError):
        calculate_water_use(
            area_ft2=True,
            depth_inches=0.5,
            events_per_week=3,
            weeks=4,
        )