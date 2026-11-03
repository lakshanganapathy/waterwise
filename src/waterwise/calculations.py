"""Water-use calculations for WaterWise.

The functions in this module calculate modeled irrigation-water
volumes from explicit user assumptions. They do not represent
measured water use or guaranteed savings.
"""

from numbers import Real


GALLONS_PER_SQUARE_FOOT_INCH = 0.623


def _validate_non_negative(
    value: Real,
    name: str,
) -> None:
    """Validate that a value is numeric and non-negative."""

    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be numeric.")

    if value < 0:
        raise ValueError(
            f"{name} must be non-negative."
        )


def calculate_water_use(
    area_ft2: Real,
    depth_inches: Real,
    events_per_week: Real,
    weeks: Real,
) -> float:
    """Calculate modeled irrigation-water use in gallons.

    Formula
    -------
    area_ft2
    * depth_inches
    * 0.623
    * events_per_week
    * weeks
    """

    _validate_non_negative(
        area_ft2,
        "area_ft2",
    )

    _validate_non_negative(
        depth_inches,
        "depth_inches",
    )

    _validate_non_negative(
        events_per_week,
        "events_per_week",
    )

    _validate_non_negative(
        weeks,
        "weeks",
    )

    if events_per_week > 14:
        raise ValueError(
            "events_per_week must not exceed 14."
        )

    if weeks == 0:
        raise ValueError(
            "weeks must be greater than zero."
        )

    gallons = (
        area_ft2
        * depth_inches
        * GALLONS_PER_SQUARE_FOOT_INCH
        * events_per_week
        * weeks
    )

    return float(gallons)


def compare_scenarios(
    area_ft2: Real,
    baseline_depth_inches: Real,
    baseline_events_per_week: Real,
    scenario_depth_inches: Real,
    scenario_events_per_week: Real,
    weeks: Real,
) -> dict[str, float | None]:
    """Compare baseline and scenario modeled water use.

    Positive modeled_difference_gallons means the scenario uses
    less modeled water than the baseline.

    Negative values mean the scenario uses more modeled water.
    """

    baseline = calculate_water_use(
        area_ft2=area_ft2,
        depth_inches=baseline_depth_inches,
        events_per_week=baseline_events_per_week,
        weeks=weeks,
    )

    scenario = calculate_water_use(
        area_ft2=area_ft2,
        depth_inches=scenario_depth_inches,
        events_per_week=scenario_events_per_week,
        weeks=weeks,
    )

    difference = baseline - scenario

    if baseline == 0:
        percentage_change = None
    else:
        percentage_change = (
            difference / baseline
        ) * 100.0

    return {
        "baseline_gallons": baseline,
        "scenario_gallons": scenario,
        "modeled_difference_gallons": difference,
        "percentage_change": percentage_change,
    }