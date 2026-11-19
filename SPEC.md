# WaterWise Specification

## 1. Product Goal

WaterWise is an Arizona-oriented outdoor water-conservation decision-support prototype.

It helps users compare their current outdoor watering assumptions with alternative scenarios and understand:

- modeled water use;
- modeled differences between scenarios;
- which conservation actions better match their priorities;
- how results change when uncertain assumptions change.

WaterWise does not provide guaranteed savings or an official watering recommendation.

---

## 2. Intended Users

WaterWise is designed for:

- Arizona households;
- schools;
- gardens;
- HOAs;
- community groups.

No account is required to plan a scenario, view results, or download a CSV.
An account is required only to save scenarios and access personal history.

---

## 3. MVP Workflow

The user should be able to:

1. Enter landscape information.
2. Describe the current watering baseline.
3. Define a proposed conservation scenario.
4. Calculate baseline and scenario water use.
5. Compare the two results.
6. Review modeled difference and percentage change.
7. Compare conservation actions using visible priorities.
8. Review low / central / high sensitivity results.
9. Download results as CSV.
10. Read the assumptions, method, and limitations.

---

## 4. Input Section

### Landscape

Inputs:

- Landscape area (ft²)
- Landscape / plant type
- Analysis duration (weeks)

Landscape types:

- Turf
- Trees and shrubs
- Mixed landscape
- Low-water landscape
- User-defined

Landscape type is descriptive in the initial MVP and does not silently change the calculation.

---

## 5. Baseline Section

Inputs:

- Baseline application depth (inches/event)
- Baseline watering frequency (events/week)

Output:

- Modeled baseline water use (gallons)

The formula used must be visible to the user.

---

## 6. Scenario Section

Inputs:

- Scenario application depth (inches/event)
- Scenario watering frequency (events/week)

Outputs:

- Modeled scenario water use (gallons)
- Modeled difference (gallons)
- Percentage change when mathematically defined

The application must allow a scenario to use more water than the baseline and report that result honestly.

---

## 7. Baseline vs Scenario Comparison

Display:

| Metric | Baseline | Scenario |
|---|---:|---:|
| Application depth | value | value |
| Events/week | value | value |
| Modeled water use | value | value |

Also display:

- modeled difference;
- percentage change;
- analysis duration.

All values must include units.

---

## 8. Conservation Action Comparison

The MVP may compare a small fixed set of actions such as:

1. Reduce watering frequency
2. Reduce application depth
3. Partial lower-water landscape conversion

Each action should have transparent criteria.

Initial criteria:

- modeled water reduction;
- relative cost;
- plant-health compatibility.

The relative-cost and plant-health values must be labeled illustrative unless supported by a documented source.

---

## 9. User Priority Weights

The user can set priorities for:

- Water reduction
- Cost
- Plant health

The interface must display the effective weights used in scoring.

Weights represent preferences.

They do not represent scientifically established universal importance.

---

## 10. Action Ranking

WaterWise should display an action comparison such as:

| Rank | Action | Priority Score |
|---:|---|---:|
| 1 | Action A | 0.xxx |
| 2 | Action B | 0.xxx |
| 3 | Action C | 0.xxx |

The score should be explainable from the normalized criteria and user-selected weights.

Ranking is decision support, not a prescription.

---

## 11. Sensitivity Panel

WaterWise should calculate:

- Low estimate
- Central estimate
- High estimate

The assumptions being varied must be shown.

The output must be labeled:

"Scenario sensitivity range"

Do not label it a confidence interval.

---

## 12. Results Summary

The main results should include:

- Modeled baseline water use
- Modeled scenario water use
- Modeled difference
- Percentage change
- Sensitivity range
- Action ranking

The user should be able to understand the main result without reading source code.

---

## 13. CSV Export

The user can download a CSV containing:

- input values;
- units;
- assumptions;
- baseline result;
- scenario result;
- modeled difference;
- percentage change;
- sensitivity results;
- priority weights;
- action scores/ranks.

Do not include personal identifiers.

---

## 14. Method and Limitations

The application must provide clearly visible sections for:

### Method

Explain:

- the water-volume equation;
- the 0.623 gallon per square-foot-inch conversion;
- baseline vs scenario comparison;
- weighted prioritization;
- sensitivity analysis.

### Limitations

Explain that actual irrigation demand and water use depend on conditions not modeled by the MVP.

---

## 15. Validation Requirements

The application must handle:

- zero landscape area;
- negative landscape area;
- zero watering frequency;
- invalid watering frequency;
- zero baseline water use;
- scenario water use greater than baseline;
- weights that do not sum to 1;
- extreme numeric inputs;
- missing required values.

Errors must be understandable to a nontechnical user.

---

## 16. Required Tests

At minimum:

### Test 1 — Typical baseline

Area:
1,000 ft²

Depth:
0.5 in/event

Frequency:
3 events/week

Duration:
4 weeks

Expected baseline:

3,738 gallons

---

### Test 2 — Reduced frequency

Baseline:

1,000 × 0.5 × 0.623 × 3 × 4

= 3,738 gallons

Scenario:

1,000 × 0.5 × 0.623 × 2 × 4

= 2,492 gallons

Expected modeled difference:

1,246 gallons

Expected percentage reduction:

33.33%

---

### Test 3 — No change

Baseline and scenario assumptions identical.

Expected modeled difference:

0 gallons

Expected percentage change:

0%

---

### Test 4 — Scenario uses more water

Scenario frequency is greater than baseline frequency.

Expected:

Negative modeled difference.

The application must not convert the result to zero.

---

### Test 5 — Zero baseline

Baseline watering frequency:

0

Expected:

Baseline water use = 0 gallons.

Percentage change should be reported as unavailable rather than dividing by zero.

---

### Test 6 — Invalid input

Landscape area:

-100 ft²

Expected:

Readable validation error.

No calculation should be presented as valid.

---

## 17. Technology

Initial implementation:

- Python
- Streamlit
- Pandas only if needed for tables/export
- pytest

Avoid unnecessary dependencies.

---

## 18. Repository Structure

Planned structure:

```text
waterwise/
├── app.py
├── METHOD.md
├── SPEC.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── waterwise/
│       ├── __init__.py
│       ├── calculations.py
│       ├── scoring.py
│       └── sensitivity.py
└── tests/
    ├── test_calculations.py
    ├── test_scoring.py
    └── test_sensitivity.py
