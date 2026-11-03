"""Tests for WaterWise interpretive insights."""

from waterwise.insights import (
    comparison_insight,
    scenario_insights,
)


def test_scenario_insights_reports_water_reduction():
    insights = scenario_insights(
        baseline_gallons=3000,
        scenario_gallons=2000,
        baseline_events_per_week=3,
        scenario_events_per_week=2,
    )

    assert any(
        item["level"] == "success"
        and "33.3% less" in item["message"]
        for item in insights
    )


def test_scenario_insights_reports_increased_water_use():
    insights = scenario_insights(
        baseline_gallons=2000,
        scenario_gallons=3000,
        baseline_events_per_week=2,
        scenario_events_per_week=3,
    )

    assert any(
        item["level"] == "warning"
        and "50.0% more" in item["message"]
        for item in insights
    )


def test_scenario_insights_reports_no_change():
    insights = scenario_insights(
        baseline_gallons=2000,
        scenario_gallons=2000,
        baseline_events_per_week=2,
        scenario_events_per_week=2,
    )

    assert any(
        item["level"] == "info"
        and "same modeled water use" in item["message"]
        for item in insights
    )


def test_scenario_insights_warns_about_large_frequency_reduction():
    insights = scenario_insights(
        baseline_gallons=3000,
        scenario_gallons=1000,
        baseline_events_per_week=3,
        scenario_events_per_week=1,
    )

    assert any(
        item["level"] == "warning"
        and "reduced substantially" in item["message"]
        for item in insights
    )


def test_comparison_insight_identifies_larger_reduction():
    result = comparison_insight(
        name_a="Scenario A",
        percentage_a=60.0,
        name_b="Scenario B",
        percentage_b=30.0,
    )

    assert result is not None
    assert "Scenario A" in result
    assert "60.0% vs. 30.0%" in result


def test_comparison_insight_handles_equal_results():
    result = comparison_insight(
        name_a="Scenario A",
        percentage_a=40.0,
        name_b="Scenario B",
        percentage_b=40.0,
    )

    assert result is not None
    assert "same modeled" in result


def test_comparison_insight_handles_missing_percentage():
    result = comparison_insight(
        name_a="Scenario A",
        percentage_a=None,
        name_b="Scenario B",
        percentage_b=40.0,
    )

    assert result is None