"""Scenario persistence helpers for WaterWise."""

from typing import Any

from waterwise.database import get_supabase_client


def save_scenario(
    user_id: str,
    scenario_name: str,
    analysis: dict[str, Any],
) -> dict[str, Any]:
    """Save a completed WaterWise analysis to Supabase."""

    if not user_id:
        raise ValueError("A signed-in user is required.")

    if not scenario_name.strip():
        raise ValueError("Scenario name is required.")

    comparison = analysis["comparison"]
    sensitivity = analysis["sensitivity"]

    record = {
        "user_id": user_id,
        "scenario_name": scenario_name.strip(),

        "landscape_area_ft2": analysis["area_ft2"],
        "landscape_type": analysis["landscape_type"],
        "analysis_weeks": analysis["weeks"],

        "baseline_depth_inches": analysis["baseline_depth"],
        "baseline_events_per_week": analysis["baseline_frequency"],

        "scenario_depth_inches": analysis["scenario_depth"],
        "scenario_events_per_week": analysis["scenario_frequency"],

        "water_weight": analysis["water_weight"],
        "cost_weight": analysis["cost_weight"],
        "plant_health_weight": analysis["plant_health_weight"],

        "baseline_gallons": comparison["baseline_gallons"],
        "scenario_gallons": comparison["scenario_gallons"],
        "modeled_difference_gallons": comparison[
            "modeled_difference_gallons"
        ],
        "percentage_change": comparison["percentage_change"],

        "sensitivity_low_gallons": sensitivity["low_gallons"],
        "sensitivity_central_gallons": sensitivity[
            "central_gallons"
        ],
        "sensitivity_high_gallons": sensitivity["high_gallons"],
    }

    supabase = get_supabase_client()

    response = (
        supabase.table("scenarios")
        .insert(record)
        .execute()
    )

    if not response.data:
        raise RuntimeError("Scenario could not be saved.")

    return response.data[0]


def list_scenarios() -> list[dict[str, Any]]:
    """Return scenarios belonging to the signed-in user.

    Row Level Security in Supabase restricts the returned records
    to the authenticated user.
    """

    supabase = get_supabase_client()

    response = (
        supabase.table("scenarios")
        .select("*")
        .order(
            "created_at",
            desc=True,
        )
        .execute()
    )

    return response.data or []


def get_scenario(
    scenario_id: int,
) -> dict[str, Any] | None:
    """Return one scenario by ID."""

    supabase = get_supabase_client()

    response = (
        supabase.table("scenarios")
        .select("*")
        .eq(
            "id",
            scenario_id,
        )
        .limit(1)
        .execute()
    )

    if not response.data:
        return None

    return response.data[0]


def delete_scenario(
    scenario_id: int,
) -> bool:
    """Delete one saved scenario."""

    supabase = get_supabase_client()

    response = (
        supabase.table("scenarios")
        .delete()
        .eq(
            "id",
            scenario_id,
        )
        .execute()
    )

    return bool(response.data)

def scenario_name_exists(
    scenario_name: str,
) -> bool:
    """Check whether the signed-in user already has this scenario name."""

    if not scenario_name.strip():
        return False

    supabase = get_supabase_client()

    response = (
        supabase.table("scenarios")
        .select("id")
        .ilike(
            "scenario_name",
            scenario_name.strip(),
        )
        .limit(1)
        .execute()
    )

    return bool(response.data)