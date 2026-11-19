# WaterWise — Design Decisions

This document records the major design choices, assumptions, scope boundaries,
and limitations of WaterWise.

## 1. Project Purpose

WaterWise is a decision-support prototype for exploring outdoor
water-conservation scenarios.

It allows users to compare a current watering baseline with a proposed
scenario and understand how changes in watering assumptions affect modeled
water use.

WaterWise is designed for exploration and education. It is not an official
irrigation recommendation system.

## 2. Why Scenario Comparison

WaterWise was designed around baseline-versus-scenario comparison rather than
trying to predict an ideal watering schedule.

This keeps the calculation transparent and allows users to investigate
questions such as:

- What happens if watering frequency is reduced?
- What happens if application depth changes?
- How large is the modeled difference between two assumptions?

## 3. Water-Use Calculation

The core calculation is:

gallons = landscape area (ft²)
× application depth (inches)
× 0.623
× watering events per week
× number of weeks

The factor 0.623 converts one inch of water applied over one square foot to
approximately 0.623 gallons.

Inputs and assumptions are kept visible so the result can be inspected rather
than treated as a black-box prediction.

## 4. Modeled vs. Measured Water Use

WaterWise outputs are modeled estimates.

The application deliberately does not describe calculated reductions as
measured or guaranteed savings.

Actual outdoor water consumption may differ because of weather, precipitation,
soil, plant characteristics, irrigation efficiency, equipment condition,
microclimate, and other factors.

## 5. Sensitivity Analysis

WaterWise varies the proposed application-depth assumption by ±20% to provide
a simple low / central / high sensitivity range.

This range is intended to show how strongly the result depends on an input
assumption.

It is not a statistical confidence interval.

## 6. Conservation-Action Ranking

WaterWise includes an illustrative multi-criteria ranking based on user
priorities such as:

- water reduction;
- lower cost; and
- plant-health compatibility.

User weights are normalized before scoring.

The weights represent user preferences rather than scientifically established
universal priorities.

The action-level criteria are illustrative and are not presented as validated
recommendations.

## 7. Authentication and Saved Scenarios

Supabase was selected to provide authentication and cloud persistence.

Saved scenarios are associated with authenticated users.

PostgreSQL Row Level Security is used so users can access only their own
scenario records.

Secrets and credentials are stored using deployment/local secret management
and are not committed to the repository.

## 8. Technology Choices

Python was selected for the calculation and decision-support logic.

Streamlit was selected for the web interface because it supports rapid
development of transparent data applications.

Supabase provides authentication and PostgreSQL-backed scenario storage.

Pytest is used for automated testing of the core Python logic.

## 9. Scope Decisions

The first portfolio release intentionally does not include:

- live utility-meter integration;
- live weather or evapotranspiration feeds;
- automatic irrigation-controller integration;
- utility-bill prediction;
- parcel-level measurements;
- a validated plant-water-demand model;
- official watering recommendations; or
- production-grade forecasting.

These features were excluded to keep the project focused on a transparent,
testable decision-support prototype.

## 10. Password Recovery

Account creation, email confirmation, sign-in, and sign-out are supported.

Full password-recovery completion is not enabled in the current portfolio
release. The incomplete recovery action is disabled rather than exposing a
partially working user flow.

## 11. Data and Privacy

WaterWise does not require private utility data or personal water-meter data
for its scenario calculations.

Users should not interpret saved scenario results as measured household water
consumption.

## 12. Current Status

WaterWise v1.0.0 is a deployed portfolio prototype.

The project demonstrates transparent modeling, sensitivity analysis,
multi-criteria decision support, authentication, user-isolated cloud
persistence, automated testing, documentation, and deployment.

## 13. Demo Access and Account Ownership

Scenario planning, results, and CSV export are available without an account.
Authentication is required only for cloud saving and personal scenario
history. Each user signs in with their own WaterWise account; saved records
are scoped to that user through Supabase Row Level Security.

The Supabase client is scoped to a Streamlit browser session because its
authentication state is mutable and must not be shared across users.
