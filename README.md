# 💧 WaterWise

## Live Application

🌐 **[Launch WaterWise](https://waterwise-decision-support.streamlit.app/)**

WaterWise is deployed on Streamlit Community Cloud.

WaterWise is a multi-user web application for exploring outdoor water-conservation scenarios.

Users can compare current watering assumptions with proposed scenarios, estimate modeled water-use changes, explore sensitivity, rank conservation actions based on personal priorities, and securely save and compare scenarios.

## Features

- Outdoor water-use scenario modeling
- Baseline vs. proposed scenario comparison
- Modeled gallon and percentage-change calculations
- ±20% sensitivity analysis
- Multi-criteria conservation-action ranking
- Interpretive insights and cautions
- User registration and authentication
- Email verification
- Password-recovery support
- Cloud scenario storage
- Personal scenario history
- Open and reuse saved scenarios
- Compare saved scenarios
- Duplicate-name protection
- Delete confirmation
- CSV result export
- Multi-user data isolation using Row Level Security
- Automated unit tests

## Technology Stack

- Python
- Streamlit
- Supabase
- PostgreSQL
- Supabase Authentication
- Row Level Security (RLS)
- Pytest
- Git / GitHub

## Water-Use Model

WaterWise uses the relationship:

```text
gallons =
landscape area (ft²)
× application depth (inches)
× 0.623
× watering events per week
× number of weeks

## Status

WaterWise is deployed and available as a live web application.

Core functionality includes multi-user authentication, scenario modeling,
sensitivity analysis, decision-support ranking, cloud persistence,
scenario comparison, insights, and user-specific data isolation.

Password-recovery completion is currently being finalized.