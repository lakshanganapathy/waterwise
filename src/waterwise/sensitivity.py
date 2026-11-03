"""Sensitivity analysis for WaterWise modeled water use."""

from numbers import Real

from .calculations import calculate_water_use


def water_use_sensitivity(
    area_ft2: Real,
    central_depth_inches: Real,
    events_per_week: Real,
    weeks: Real,
    variation: Real = 0.20,
) -> dict[str, float]:
    """Calculate low, central, and high modeled water-use estimates.

    The low and high estimates vary application depth around the
    central assumption.

    This is a scenario sensitivity range, not a confidence interval.
    """

    if isinstance(variation, bool) or not isinstance(variation, Real):
        raise TypeError("variation must be numeric.")

    if variation < 0 or variation > 1:
        raise ValueError(
            "variation must be between 0 and 1."
        )

    low_depth = central_depth_inches * (1 - variation)
    high_depth = central_depth_inches * (1 + variation)

    low = calculate_water_use(
        area_ft2,
        low_depth,
        events_per_week,
        weeks,
    )

    central = calculate_water_use(
        area_ft2,
        central_depth_inches,
        events_per_week,
        weeks,
    )

    high = calculate_water_use(
        area_ft2,
        high_depth,
        events_per_week,
        weeks,
    )

    return {
        "low_gallons": low,
        "central_gallons": central,
        "high_gallons": high,
    }