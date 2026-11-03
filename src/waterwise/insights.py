"""Interpretive insights for WaterWise scenario results."""


def scenario_insights(
    baseline_gallons: float,
    scenario_gallons: float,
    baseline_events_per_week: float,
    scenario_events_per_week: float,
) -> list[dict[str, str]]:
    """Generate cautious, transparent insights for one scenario."""

    insights = []

    if baseline_gallons > 0:
        reduction_pct = (
            (baseline_gallons - scenario_gallons)
            / baseline_gallons
            * 100
        )

        if reduction_pct > 0:
            insights.append(
                {
                    "level": "success",
                    "message": (
                        f"The proposed scenario uses "
                        f"{reduction_pct:.1f}% less modeled water "
                        "than the baseline under the entered assumptions."
                    ),
                }
            )

        elif reduction_pct < 0:
            insights.append(
                {
                    "level": "warning",
                    "message": (
                        f"The proposed scenario uses "
                        f"{abs(reduction_pct):.1f}% more modeled water "
                        "than the baseline under the entered assumptions."
                    ),
                }
            )

        else:
            insights.append(
                {
                    "level": "info",
                    "message": (
                        "The proposed scenario has the same modeled "
                        "water use as the baseline."
                    ),
                }
            )

    if scenario_events_per_week < baseline_events_per_week:

        reduction = (
            baseline_events_per_week
            - scenario_events_per_week
        )

        if reduction >= 2:
            insights.append(
                {
                    "level": "warning",
                    "message": (
                        "Watering frequency is reduced substantially "
                        f"from {baseline_events_per_week:g} to "
                        f"{scenario_events_per_week:g} events/week. "
                        "WaterWise does not determine whether this "
                        "schedule is appropriate for the selected plants, "
                        "soil, weather, or local watering requirements."
                    ),
                }
            )

    return insights


def comparison_insight(
    name_a: str,
    percentage_a: float | None,
    name_b: str,
    percentage_b: float | None,
) -> str | None:
    """Describe which scenario has greater modeled water reduction."""

    if percentage_a is None or percentage_b is None:
        return None

    if percentage_a > percentage_b:
        return (
            f"{name_a} produces the larger modeled water reduction "
            f"({percentage_a:.1f}% vs. {percentage_b:.1f}%) "
            "under the entered assumptions."
        )

    if percentage_b > percentage_a:
        return (
            f"{name_b} produces the larger modeled water reduction "
            f"({percentage_b:.1f}% vs. {percentage_a:.1f}%) "
            "under the entered assumptions."
        )

    return (
        f"{name_a} and {name_b} produce the same modeled "
        f"percentage change ({percentage_a:.1f}%)."
    )