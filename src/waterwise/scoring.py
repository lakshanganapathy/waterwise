"""Transparent scoring and ranking for WaterWise actions."""

from numbers import Real
from typing import Mapping


def _validate_numeric(
    value: Real,
    name: str,
) -> None:
    """Validate a numeric value."""

    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be numeric.")


def weighted_score(
    criteria: Mapping[str, Real],
    weights: Mapping[str, Real],
) -> float:
    """Calculate a transparent weighted action score.

    Criterion values are expected to be normalized to 0-1,
    where higher values represent a more preferred outcome.

    Weights are normalized automatically.
    """

    if not criteria:
        raise ValueError("criteria must not be empty.")

    if not weights:
        raise ValueError("weights must not be empty.")

    if set(criteria) != set(weights):
        raise ValueError(
            "criteria and weights must contain the same keys."
        )

    for name, value in criteria.items():
        _validate_numeric(value, f"criterion '{name}'")

        if value < 0 or value > 1:
            raise ValueError(
                "criterion values must be between 0 and 1."
            )

    for name, weight in weights.items():
        _validate_numeric(weight, f"weight '{name}'")

        if weight < 0:
            raise ValueError(
                "weights must be non-negative."
            )

    total_weight = sum(weights.values())

    if total_weight == 0:
        raise ValueError(
            "total weight must be greater than zero."
        )

    return float(
        sum(
            criteria[name]
            * (weights[name] / total_weight)
            for name in criteria
        )
    )


def rank_actions(
    actions: Mapping[str, Mapping[str, Real]],
    weights: Mapping[str, Real],
) -> list[tuple[str, float]]:
    """Rank conservation actions from highest to lowest score."""

    if not actions:
        raise ValueError("actions must not be empty.")

    scored_actions = []

    for action_name, criteria in actions.items():
        if not isinstance(action_name, str):
            raise TypeError(
                "action names must be strings."
            )

        score = weighted_score(
            criteria,
            weights,
        )

        scored_actions.append(
            (action_name, score)
        )

    return sorted(
        scored_actions,
        key=lambda item: item[1],
        reverse=True,
    )