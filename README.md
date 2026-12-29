# 💧 WaterWise

## 🌐 Live Interactive Application

### **[Try WaterWise →](https://waterwise-decision-support.streamlit.app/)**

Explore an outdoor water-conservation scenario, compare current and proposed modeled water use, run sensitivity analysis, and download the results.

**No account is required** to use the planner, analyze a scenario, or download results.

WaterWise is a multi-user web application for exploring outdoor water-conservation scenarios. Anyone can use the planner, view results, and download a CSV without an account. An account is required only to save scenarios and access personal history.

Users can compare current watering assumptions with proposed scenarios, estimate modeled water-use changes, explore sensitivity, rank conservation actions based on personal priorities, and securely save and compare scenarios.
## Application Preview

### Plan a Water-Conservation Scenario

Configure the landscape, analysis period, current watering assumptions, proposed changes, and decision priorities.

![WaterWise scenario planning](docs/images/waterwise-plan.png)

### Analyze Modeled Water Use

WaterWise compares baseline and proposed water use, quantifies modeled savings, performs sensitivity analysis, and provides transparent decision-support insights.

![WaterWise modeled results](docs/images/waterwise-results.png)

### Save and Compare Scenarios

Authenticated users can securely save scenarios and compare modeled outcomes across different assumptions.

![WaterWise scenario comparison](docs/images/waterwise-comparison.png)

### Transparent by Design

WaterWise documents its calculation method, assumptions, sensitivity approach, and limitations directly in the application.

![WaterWise method and limitations](docs/images/waterwise-method.png)
## Features

- Outdoor water-use scenario modeling
- Baseline vs. proposed scenario comparison
- Modeled gallon and percentage-change calculations
- ±20% sensitivity analysis
- Multi-criteria conservation-action ranking
- Interpretive insights and cautions
- No-login demo access to planning, results, and CSV export
- User registration and authentication
- Email verification
- Password recovery is not yet available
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

Password recovery is not enabled in this release.
