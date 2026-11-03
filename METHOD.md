# WaterWise Method

## 1. Purpose

WaterWise is an Arizona-focused outdoor water-conservation scenario tool.

It helps households, schools, gardens, HOAs, and community groups compare a current outdoor-watering baseline with alternative conservation scenarios.

WaterWise produces modeled estimates for decision support. It does not measure actual water use, predict a utility bill, replace local watering guidance, or guarantee water savings.

---

## 2. Core Calculation

WaterWise estimates irrigation water volume from:

- landscape area;
- water application depth per watering event;
- watering frequency;
- analysis duration.

### Volume conversion

One inch of water applied over one square foot is approximately:

0.623 gallons

Therefore:

Modeled water use (gallons) =

landscape area (ft²)
× application depth (inches/event)
× 0.623 (gallons per ft²-inch)
× watering events per week
× number of weeks

The same equation is used for both the baseline and proposed scenario.

---

## 3. Inputs

### Landscape area

Unit: square feet (ft²)

Valid range:

0 to 1,000,000 ft²

The value represents the outdoor landscape area being evaluated.

---

### Application depth

Unit: inches per watering event

This represents the assumed average depth of water applied during one irrigation event.

Because actual application depth depends on irrigation equipment, operating time, pressure, distribution uniformity, soil, and other conditions, WaterWise treats this as an explicit user-visible assumption.

The application depth must not be presented as a measured value unless the user supplies a measured value.

---

### Watering frequency

Unit: watering events per week

Baseline frequency represents the current assumed watering pattern.

Scenario frequency represents the proposed watering pattern.

Valid range:

0 to 14 events per week.

---

### Analysis duration

Unit: weeks

Default:

52 weeks

The user may select a shorter analysis period when appropriate.

---

### Landscape / plant type

WaterWise may allow the user to describe the landscape using categories such as:

- turf;
- trees and shrubs;
- mixed landscape;
- low-water landscape;
- user-defined.

In the initial version, landscape type provides context and does not automatically impose an undocumented water requirement.

Any future plant-specific coefficient must have a documented source or be clearly labeled illustrative and editable.

---

## 4. Baseline Estimate

The baseline represents the user's current watering assumptions.

baseline_gallons =

area_ft2
× baseline_depth_inches
× 0.623
× baseline_events_per_week
× weeks

Example:

Area = 1,000 ft²

Application depth = 0.5 inches/event

Frequency = 3 events/week

Duration = 4 weeks

Baseline:

1,000 × 0.5 × 0.623 × 3 × 4

= 3,738 gallons

This is a modeled estimate, not a meter reading.

---

## 5. Scenario Estimate

The scenario represents a proposed change.

scenario_gallons =

area_ft2
× scenario_depth_inches
× 0.623
× scenario_events_per_week
× weeks

Example:

Area = 1,000 ft²

Scenario depth = 0.5 inches/event

Scenario frequency = 2 events/week

Duration = 4 weeks

Scenario:

1,000 × 0.5 × 0.623 × 2 × 4

= 2,492 gallons

---

## 6. Modeled Difference

modeled_difference = baseline_gallons - scenario_gallons

Using the example:

3,738 - 2,492 = 1,246 gallons

Positive value:

The scenario uses less modeled water than the baseline.

Zero:

The modeled water use is unchanged.

Negative value:

The scenario uses more modeled water than the baseline.

WaterWise must not force negative differences to zero.

---

## 7. Percentage Change

When baseline water use is greater than zero:

percentage_change =

(baseline_gallons - scenario_gallons)
÷ baseline_gallons
× 100

If baseline water use is zero, WaterWise must not calculate a misleading percentage.

---

## 8. Conservation Actions

WaterWise can compare candidate actions such as:

- reduce watering frequency;
- reduce application depth;
- convert part of a landscape to a lower-water scenario;
- improve irrigation assumptions;
- user-defined conservation scenario.

These are scenarios for comparison, not guaranteed recommendations.

---

## 9. Transparent Prioritization

Candidate conservation actions may be compared using criteria such as:

- modeled water reduction;
- estimated relative cost;
- plant-health compatibility.

The initial scoring model is:

priority score =
water-reduction score × water-reduction weight
+ cost score × cost weight
+ plant-health score × plant-health weight

All criteria must be normalized to a consistent direction where a larger normalized value represents a more preferred outcome.

Weights represent user preferences, not objective scientific truth.

Weights may be normalized automatically when they do not sum to 1, provided the interface clearly displays the effective weights used.

---

## 10. Sensitivity Analysis

WaterWise must not imply that one modeled estimate is exact.

For assumptions that are uncertain, WaterWise can evaluate:

- Low estimate
- Central estimate
- High estimate

For example, an assumed application depth may be varied around the central assumption.

The resulting range is a scenario sensitivity range.

It must not be described as a statistical confidence interval unless a defensible statistical model is implemented.

---

## 11. Output

WaterWise should report:

- modeled baseline water use;
- modeled scenario water use;
- modeled difference;
- percentage change when defined;
- assumptions used;
- scenario sensitivity range;
- conservation-action ranking when applicable.

Units must always be displayed.

---

## 12. Validation Rules

WaterWise must reject:

- negative landscape area;
- negative application depth;
- negative watering frequency;
- invalid analysis duration;
- missing required values.

Zero area and zero watering frequency are valid but must be handled clearly.

Extreme values should produce a warning when appropriate rather than silently generating misleading output.

---

## 13. Limitations

WaterWise is a decision-support prototype.

Its outputs are modeled estimates.

Actual outdoor water use may differ because of:

- irrigation-system efficiency;
- precipitation;
- evapotranspiration;
- soil characteristics;
- plant species;
- plant maturity;
- shade;
- slope;
- microclimate;
- irrigation scheduling;
- equipment condition;
- local watering restrictions.

WaterWise does not currently use:

- utility meter data;
- live weather;
- live evapotranspiration data;
- irrigation-controller data;
- parcel-level measurements;
- a validated plant-water-demand model.

---

## 14. Required Output Language

Use:

"Modeled baseline water use"

"Modeled scenario water use"

"Modeled difference"

"Scenario sensitivity range"

Avoid:

"Guaranteed savings"

"Actual savings"

"WaterWise predicts your bill"

"Recommended watering schedule"

unless future evidence supports those claims.