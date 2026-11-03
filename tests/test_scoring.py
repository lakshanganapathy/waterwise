import pytest

from waterwise.scoring import (
    rank_actions,
    weighted_score,
)


def test_weighted_score():
    criteria = {
        "water_reduction": 0.8,
        "cost": 1.0,
        "plant_health": 0.6,
    }

    weights = {
        "water_reduction": 0.5,
        "cost": 0.3,
        "plant_health": 0.2,
    }

    result = weighted_score(
        criteria,
        weights,
    )

    assert result == pytest.approx(0.82)


def test_weights_are_normalized():
    criteria = {
        "water_reduction": 0.8,
        "cost": 1.0,
        "plant_health": 0.6,
    }

    result_1 = weighted_score(
        criteria,
        {
            "water_reduction": 0.5,
            "cost": 0.3,
            "plant_health": 0.2,
        },
    )

    result_2 = weighted_score(
        criteria,
        {
            "water_reduction": 5,
            "cost": 3,
            "plant_health": 2,
        },
    )

    assert result_1 == pytest.approx(result_2)


def test_rank_actions():
    actions = {
        "Reduce watering frequency": {
            "water_reduction": 0.8,
            "cost": 1.0,
            "plant_health": 0.6,
        },
        "Reduce application depth": {
            "water_reduction": 0.65,
            "cost": 0.9,
            "plant_health": 0.75,
        },
        "Partial landscape conversion": {
            "water_reduction": 1.0,
            "cost": 0.3,
            "plant_health": 0.85,
        },
    }

    weights = {
        "water_reduction": 0.5,
        "cost": 0.3,
        "plant_health": 0.2,
    }

    result = rank_actions(
        actions,
        weights,
    )

    assert result[0][0] == "Reduce watering frequency"
    assert result[0][1] == pytest.approx(0.82)

    assert result[1][0] == "Partial landscape conversion"
    assert result[1][1] == pytest.approx(0.76)

    assert result[2][0] == "Reduce application depth"
    assert result[2][1] == pytest.approx(0.745)


def test_zero_total_weight_rejected():
    with pytest.raises(ValueError):
        weighted_score(
            {
                "water_reduction": 0.8,
                "cost": 0.7,
            },
            {
                "water_reduction": 0,
                "cost": 0,
            },
        )


def test_negative_weight_rejected():
    with pytest.raises(ValueError):
        weighted_score(
            {
                "water_reduction": 0.8,
                "cost": 0.7,
            },
            {
                "water_reduction": 1.0,
                "cost": -0.2,
            },
        )


def test_mismatched_keys_rejected():
    with pytest.raises(ValueError):
        weighted_score(
            {
                "water_reduction": 0.8,
                "cost": 0.7,
            },
            {
                "water_reduction": 0.5,
                "plant_health": 0.5,
            },
        )


def test_criterion_above_one_rejected():
    with pytest.raises(ValueError):
        weighted_score(
            {
                "water_reduction": 1.2,
                "cost": 0.7,
            },
            {
                "water_reduction": 0.5,
                "cost": 0.5,
            },
        )


def test_empty_actions_rejected():
    with pytest.raises(ValueError):
        rank_actions(
            {},
            {
                "water_reduction": 1.0,
            },
        )