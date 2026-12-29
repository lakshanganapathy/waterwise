"""WaterWise — outdoor water-conservation scenario planner."""

import csv
import io
import sys
from pathlib import Path

import streamlit as st


# =========================================================
# LOCAL PACKAGE SETUP
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parent
SRC_DIR = PROJECT_ROOT / "src"

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from waterwise.calculations import compare_scenarios
from waterwise.scoring import rank_actions
from waterwise.sensitivity import water_use_sensitivity
#from waterwise.scenarios import save_scenario
from waterwise.auth import (
    get_current_user_id,
    sign_in,
    sign_out,
    sign_up,
)

from waterwise.scenarios import (
    delete_scenario,
    get_scenario,
    list_scenarios,
    save_scenario,
    scenario_name_exists,

)

from waterwise.insights import (
    comparison_insight,
    scenario_insights,
)

# =========================================================
# PAGE SETUP
# =========================================================

st.set_page_config(
    page_title="WaterWise",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# =========================================================
# DESIGN SYSTEM
# =========================================================

st.markdown(
    """
<style>

/* ---------- PAGE ---------- */

.stApp {
    background:
        linear-gradient(
            180deg,
            #F7F4EC 0%,
            #F6FAFB 30%,
            #FFFFFF 70%
        );
    color: #173042;
}

.block-container {
    max-width: 1180px;
    padding-top: 1.4rem;
    padding-bottom: 4rem;
}


/* ---------- HERO ---------- */

.ww-hero {
    background:
        linear-gradient(
            120deg,
            #123B5D 0%,
            #1677A8 52%,
            #31A6A0 100%
        );

    border-radius: 24px;
    padding: 32px 38px;
    margin-bottom: 22px;

    box-shadow:
        0 16px 40px rgba(18, 59, 93, 0.15);

    color: white;
}

.ww-eyebrow {
    color: #D9F7F4;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 0.16em;
    margin-bottom: 8px;
}

.ww-hero-title {
    color: white;
    font-size: 46px;
    font-weight: 800;
    letter-spacing: -0.04em;
    margin: 0;
}

.ww-hero-copy {
    color: #F3FFFF;
    font-size: 16px;
    line-height: 1.6;
    max-width: 700px;
    margin-top: 10px;
    margin-bottom: 0;
}


/* ---------- SECTION LABEL ---------- */

.ww-section-label {
    color: #1677A8;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 0.14em;
    margin-bottom: 6px;
}


/* ---------- CARDS ---------- */

.ww-card {
    background: rgba(255, 255, 255, 0.92);
    border: 1px solid #DCE8EB;
    border-radius: 18px;
    padding: 20px 22px;
    margin-bottom: 14px;

    box-shadow:
        0 7px 24px rgba(18, 59, 93, 0.055);
}

.ww-card-title {
    color: #173042;
    font-size: 18px;
    font-weight: 750;
    margin-bottom: 5px;
}

.ww-card-copy {
    color: #667C85;
    font-size: 13px;
    line-height: 1.5;
}


/* ---------- RESULT HERO ---------- */

.ww-result {
    background:
        linear-gradient(
            120deg,
            #E8F7F5,
            #EDF6FA
        );

    border: 1px solid #CDE7E7;
    border-radius: 22px;
    padding: 26px;
    text-align: center;
    margin: 12px 0 22px 0;
}

.ww-result-label {
    color: #54727A;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 0.13em;
}

.ww-result-value {
    color: #123B5D;
    font-size: 44px;
    font-weight: 800;
    letter-spacing: -0.04em;
    margin-top: 4px;
}

.ww-result-sub {
    color: #497079;
    font-size: 15px;
}


/* ---------- METRICS ---------- */

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #DCE8EB;
    border-radius: 17px;
    padding: 19px;

    box-shadow:
        0 6px 20px rgba(18, 59, 93, 0.06);
}

div[data-testid="stMetricLabel"] {
    color: #647B84;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #123B5D;
}


/* ---------- TABS ---------- */

button[data-baseweb="tab"] {
    font-size: 15px;
    font-weight: 700;
    padding-left: 22px;
    padding-right: 22px;
}

div[data-baseweb="tab-list"] {
    gap: 8px;
    margin-bottom: 20px;
}


/* ---------- INPUTS ---------- */

div[data-baseweb="input"] {
    background: white;
    border-radius: 11px;
}

div[data-baseweb="select"] > div {
    background: white;
    border-radius: 11px;
}


/* ---------- PRIMARY BUTTON ---------- */

.stButton > button[kind="primary"] {
    width: 100%;
    min-height: 52px;

    background:
        linear-gradient(
            90deg,
            #1677A8,
            #31A6A0
        );

    color: white;
    border: none;
    border-radius: 13px;

    font-size: 15px;
    font-weight: 750;

    box-shadow:
        0 7px 20px rgba(22, 119, 168, 0.17);
}

.stButton > button[kind="primary"]:hover {
    color: white;

    background:
        linear-gradient(
            90deg,
            #105F88,
            #278D89
        );

    transform: translateY(-1px);
}


/* ---------- DOWNLOAD ---------- */

.stDownloadButton > button {
    width: 100%;
    min-height: 48px;

    background: white;
    color: #1677A8;

    border: 1px solid #1677A8;
    border-radius: 12px;

    font-weight: 700;
}

.stDownloadButton > button:hover {
    background: #EAF7F6;
    color: #123B5D;
}


/* ---------- RANKING ---------- */

.ww-rank {
    background: white;
    border: 1px solid #DCE8EB;
    border-radius: 15px;

    padding: 15px 18px;
    margin: 8px 0;
}

.ww-rank-number {
    color: #1677A8;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 0.1em;
}

.ww-rank-name {
    color: #173042;
    font-size: 16px;
    font-weight: 700;
}

.ww-rank-score {
    color: #607780;
    font-size: 13px;
}


/* ---------- SECONDARY TEXT ---------- */

.stCaption,
small {
    color: #6B7F87 !important;
}

hr {
    border: none;
    border-top: 1px solid #DCE8EB;
}


/* ---------- MOBILE ---------- */

@media (max-width: 768px) {

    /* Page spacing */
    .block-container {
        padding-left: 0.75rem;
        padding-right: 0.75rem;
        padding-top: 1rem;
    }

    /* Hero */
    .ww-hero {
        padding: 20px 18px;
        border-radius: 22px;
    }

    .ww-hero-title {
        font-size: 30px;
        line-height: 1.15;
    }

    /* Results */
    .ww-result-value {
        font-size: 32px;
        line-height: 1.15;
    }

    /* Tabs: allow horizontal scrolling instead of clipping */
    div[data-baseweb="tab-list"] {
        overflow-x: auto;
        overflow-y: hidden;
        flex-wrap: nowrap;
        gap: 4px;
        margin-bottom: 14px;
        scrollbar-width: none;
    }

    div[data-baseweb="tab-list"]::-webkit-scrollbar {
        display: none;
    }

    button[data-baseweb="tab"] {
        flex: 0 0 auto;
        min-width: max-content;
        font-size: 14px;
        padding-left: 12px;
        padding-right: 12px;
        white-space: nowrap;
    }

    /* Keep informational messages readable */
    div[data-testid="stAlert"] {
        font-size: 15px;
        line-height: 1.45;
    }

    /* Buttons should fit the phone width */
    div[data-testid="stButton"] button,
    div[data-testid="stDownloadButton"] button {
        width: 100%;
        min-height: 46px;
    }
}

</style>
""",
    unsafe_allow_html=True,
)
# =========================================================
# AUTHENTICATION
# =========================================================

if "authenticated_user" not in st.session_state:
    st.session_state.authenticated_user = None


if st.session_state.authenticated_user is None:
    st.info(
        "Demo mode: plan scenarios, review results, and download a CSV "
        "without an account. Sign in only to save scenarios and view history."
    )

    with st.expander("Sign in or create an account"):
        login_tab, signup_tab = st.tabs(["Sign in", "Create account"])

        with login_tab:
            login_email = st.text_input("Email", key="login_email")
            login_password = st.text_input(
                "Password", type="password", key="login_password"
            )
            if st.button("Sign in", type="primary", key="signin_button"):
                try:
                    response = sign_in(login_email, login_password)
                    if response.user is not None:
                        st.session_state.authenticated_user = response.user
                        st.rerun()
                    st.error("Unable to sign in.")
                except Exception as exc:
                    st.error(f"Sign in failed: {exc}")

            st.caption(
                "Password recovery is not available yet. Contact the "
                "WaterWise administrator if you need help accessing an account."
            )

        with signup_tab:
            signup_email = st.text_input("Email", key="signup_email")
            signup_password = st.text_input(
                "Password", type="password", key="signup_password"
            )
            signup_confirm_password = st.text_input(
                "Confirm password", type="password", key="signup_confirm_password"
            )
            if st.button("Create account", key="signup_button"):
                if signup_password != signup_confirm_password:
                    st.error("Passwords do not match.")
                else:
                    try:
                        response = sign_up(signup_email, signup_password)
                        if response.user is not None:
                            st.success(
                                "Account created. Check your email and confirm "
                                "your address before signing in."
                            )
                        else:
                            st.error("Unable to create the account.")
                    except Exception as exc:
                        st.error(f"Account creation failed: {exc}")

# =========================================================
# HERO
# =========================================================

st.markdown(
    """
<div class="ww-hero">
<div class="ww-eyebrow">ARIZONA · OUTDOOR WATER DECISION SUPPORT</div>
<div class="ww-hero-title">💧 WaterWise</div>
<p class="ww-hero-copy">
Compare outdoor water-conservation scenarios, explore trade-offs,
and understand how assumptions affect modeled water use before
deciding what changes are worth investigating.
</p>
</div>
""",
    unsafe_allow_html=True,
)

st.info(
    "WaterWise provides modeled estimates for decision support. "
    "It does not provide meter readings, guaranteed savings, "
    "utility-bill predictions, or official watering recommendations."
)
user = st.session_state.authenticated_user

if user is not None:
    account_col1, account_col2 = st.columns([5, 1])
    with account_col1:
        st.caption(f"Signed in as {user.email}")
    with account_col2:
        if st.button("Sign out"):
            try:
                sign_out()
            finally:
                st.session_state.authenticated_user = None
                st.session_state.selected_scenario = None
                st.session_state.analysis = None
                st.rerun()

# =========================================================
# SESSION STATE
# =========================================================

if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "selected_scenario" not in st.session_state:
    st.session_state.selected_scenario = None
if "scenario_pending_delete" not in st.session_state:
    st.session_state.scenario_pending_delete = None
if "pending_scenario_reuse" not in st.session_state:
    st.session_state.pending_scenario_reuse = None


if st.session_state.pending_scenario_reuse is not None:

    reuse = st.session_state.pending_scenario_reuse

    st.session_state.plan_area_ft2 = reuse["area_ft2"]
    st.session_state.plan_landscape_type = reuse["landscape_type"]
    st.session_state.plan_weeks = reuse["weeks"]

    st.session_state.plan_baseline_depth = reuse["baseline_depth"]
    st.session_state.plan_baseline_frequency = reuse[
        "baseline_frequency"
    ]

    st.session_state.plan_scenario_depth = reuse["scenario_depth"]
    st.session_state.plan_scenario_frequency = reuse[
        "scenario_frequency"
    ]

    st.session_state.plan_water_weight = reuse["water_weight"]
    st.session_state.plan_cost_weight = reuse["cost_weight"]
    st.session_state.plan_plant_health_weight = reuse[
        "plant_health_weight"
    ]

    st.session_state.pending_scenario_reuse = None
# =========================================================
# TABS
# =========================================================

plan_tab, results_tab, history_tab, method_tab = st.tabs(
    [
        "◉  Plan scenario",
        "▦  Results",
        "◷  My scenarios",
        "ⓘ  Method & limitations",
    ]
)


# =========================================================
# TAB 1 — PLAN
# =========================================================

with plan_tab:

    st.markdown(
        '<div class="ww-section-label">SCENARIO SETUP</div>',
        unsafe_allow_html=True,
    )

    st.subheader("Describe the landscape")

    landscape_left, landscape_right = st.columns(
        [1.2, 1],
        gap="large",
    )

    with landscape_left:

        st.markdown(
            """
<div class="ww-card">
<div class="ww-card-title">Your landscape</div>
<div class="ww-card-copy">
Describe the outdoor area you want to evaluate.
</div>
</div>
""",
            unsafe_allow_html=True,
        )

        area_ft2 = st.number_input(
            "Landscape area",
            min_value=0.0,
            max_value=1_000_000.0,
            value=1000.0,
            step=100.0,
            help="Area in square feet.",
            key="plan_area_ft2",
        )

        landscape_type = st.selectbox(
            "Landscape type",
            [
                "Turf",
                "Trees and shrubs",
                "Mixed landscape",
                "Low-water landscape",
                "User-defined",
            ],
            key="plan_landscape_type",

        )

    with landscape_right:

        st.markdown(
            """
<div class="ww-card">
<div class="ww-card-title">Analysis period</div>
<div class="ww-card-copy">
Choose how many weeks the scenario should represent.
</div>
</div>
""",
            unsafe_allow_html=True,
        )

        weeks = st.number_input(
            "Duration",
            min_value=1,
            max_value=52,
            value=4,
            step=1,
            help="Analysis duration in weeks.",
            key="plan_weeks",

        )

        st.caption(
            f"Current analysis period: {weeks} week"
            f"{'' if weeks == 1 else 's'}."
        )

    st.divider()

    st.markdown(
        '<div class="ww-section-label">COMPARE WATERING ASSUMPTIONS</div>',
        unsafe_allow_html=True,
    )

    st.subheader("Current vs. proposed")

    current_col, arrow_col, proposed_col = st.columns(
        [1, 0.12, 1],
        gap="medium",
    )

    with current_col:

        st.markdown(
            """
<div class="ww-card">
<div class="ww-card-title">Current baseline</div>
<div class="ww-card-copy">
Your current watering assumptions.
</div>
</div>
""",
            unsafe_allow_html=True,
        )

        baseline_depth = st.number_input(
            "Application depth · current",
            min_value=0.0,
            value=0.50,
            step=0.05,
            format="%.2f",
            help="Inches of water per watering event.",
            key="plan_baseline_depth",

        )

        baseline_frequency = st.number_input(
            "Watering frequency · current",
            min_value=0.0,
            max_value=14.0,
            value=3.0,
            step=1.0,
            help="Watering events per week.",
            key="plan_baseline_frequency",

        )

    with arrow_col:
        st.markdown(
            "<div style='text-align:center; padding-top:110px;"
            "font-size:28px; color:#31A6A0;'>→</div>",
            unsafe_allow_html=True,
        )

    with proposed_col:

        st.markdown(
            """
<div class="ww-card">
<div class="ww-card-title">Proposed scenario</div>
<div class="ww-card-copy">
Change the assumptions you want to investigate.
</div>
</div>
""",
            unsafe_allow_html=True,
        )

        scenario_depth = st.number_input(
            "Application depth · proposed",
            min_value=0.0,
            value=0.50,
            step=0.05,
            format="%.2f",
            help="Inches of water per watering event.",
            key="plan_scenario_depth",

        )

        scenario_frequency = st.number_input(
            "Watering frequency · proposed",
            min_value=0.0,
            max_value=14.0,
            value=2.0,
            step=1.0,
            help="Watering events per week.",
            key="plan_scenario_frequency",

        )

    st.divider()

    st.markdown(
        '<div class="ww-section-label">YOUR PRIORITIES</div>',
        unsafe_allow_html=True,
    )

    st.subheader("What matters most?")

    st.caption(
        "These preferences affect only the illustrative conservation-action "
        "ranking. They do not change the water-use equation."
    )

    priority1, priority2, priority3 = st.columns(3)

    with priority1:
        water_weight = st.slider(
            "Water reduction",
            0,
            100,
            50,
            5,
            key="plan_water_weight",

        )

    with priority2:
        cost_weight = st.slider(
            "Lower cost",
            0,
            100,
            30,
            5,
            key="plan_cost_weight",

        )

    with priority3:
        plant_health_weight = st.slider(
            "Plant-health compatibility",
            0,
            100,
            20,
            5,
            key="plan_plant_health_weight",

        )

    total_weight = (
        water_weight
        + cost_weight
        + plant_health_weight
    )

    if total_weight == 0:

        st.warning(
            "Set at least one priority above zero before analyzing."
        )

    else:

        effective_water = water_weight / total_weight
        effective_cost = cost_weight / total_weight
        effective_plant = plant_health_weight / total_weight

        st.caption(
            "Effective priorities · "
            f"Water {effective_water:.0%} · "
            f"Cost {effective_cost:.0%} · "
            f"Plant health {effective_plant:.0%}"
        )

    st.write("")

    analyze = st.button(
        "Analyze scenario →",
        type="primary",
        use_container_width=True,
    )
    if analyze:

        if area_ft2 <= 0:
            st.error(
                "Landscape area must be greater than zero."
            )

        elif baseline_depth <= 0:
            st.error(
                "Baseline application depth must be greater than zero."
            )

        elif baseline_frequency <= 0:
            st.error(
                "Baseline watering frequency must be greater than zero."
            )

        elif total_weight == 0:
            st.error(
                "Set at least one conservation priority above zero."
            )

                

    else:

        comparison = compare_scenarios(
                area_ft2=area_ft2,
                baseline_depth_inches=baseline_depth,
                baseline_events_per_week=baseline_frequency,
                scenario_depth_inches=scenario_depth,
                scenario_events_per_week=scenario_frequency,
                weeks=weeks,
            )

        sensitivity = water_use_sensitivity(
                area_ft2=area_ft2,
                central_depth_inches=scenario_depth,
                events_per_week=scenario_frequency,
                weeks=weeks,
                variation=0.20,
            )

        actions = {
                "Reduce watering frequency": {
                    "water_reduction": 0.80,
                    "cost": 1.00,
                    "plant_health": 0.60,
                },
                "Reduce application depth": {
                    "water_reduction": 0.65,
                    "cost": 0.90,
                    "plant_health": 0.75,
                },
                "Partial lower-water landscape conversion": {
                    "water_reduction": 1.00,
                    "cost": 0.30,
                    "plant_health": 0.85,
                },
                }

        weights = {
                "water_reduction": water_weight,
                "cost": cost_weight,
                "plant_health": plant_health_weight,
                  }
        if total_weight > 0:
            ranking = rank_actions(
                 actions,
                 weights,
                 )
        else:
             ranking = []
        

        st.session_state.analysis = {
                "area_ft2": area_ft2,
                "landscape_type": landscape_type,
                "weeks": weeks,

                "baseline_depth": baseline_depth,
                "baseline_frequency": baseline_frequency,

                "scenario_depth": scenario_depth,
                "scenario_frequency": scenario_frequency,

                "water_weight": water_weight,
                "cost_weight": cost_weight,
                "plant_health_weight": plant_health_weight,

                "comparison": comparison,
                "sensitivity": sensitivity,
                "ranking": ranking,
                                       }

        st.success(
                "Scenario analyzed. Open the Results tab to review it."
                  )


# =========================================================
# TAB 2 — RESULTS
# =========================================================

with results_tab:

    analysis = st.session_state.analysis

    if analysis is None:

        st.markdown(
            """
<div class="ww-card">
<div class="ww-card-title">No scenario analyzed yet</div>
<div class="ww-card-copy">
Open the Plan scenario tab, enter your assumptions, and select
Analyze scenario. Your results will appear here.
</div>
</div>
""",
            unsafe_allow_html=True,
        )

    else:

        comparison = analysis["comparison"]
        sensitivity = analysis["sensitivity"]
        ranking = analysis["ranking"]

        baseline = comparison["baseline_gallons"]
        scenario = comparison["scenario_gallons"]
        difference = comparison["modeled_difference_gallons"]
        percentage = comparison["percentage_change"]

        st.markdown(
            '<div class="ww-section-label">MODELED SCENARIO RESULT</div>',
            unsafe_allow_html=True,
        )

        if difference > 0:

            result_value = f"{difference:,.0f} gal less"

            if percentage is not None:
                result_sub = (
                    f"{percentage:.1f}% lower modeled water use "
                    "than the baseline"
                )
            else:
                result_sub = "Lower modeled water use than baseline"

        elif difference < 0:

            result_value = f"{abs(difference):,.0f} gal more"

            if percentage is not None:
                result_sub = (
                    f"{abs(percentage):.1f}% higher modeled water use "
                    "than the baseline"
                )
            else:
                result_sub = "Higher modeled water use than baseline"

        else:

            result_value = "No modeled change"
            result_sub = "Baseline and proposed scenario are equal"

        st.markdown(
            f"""
<div class="ww-result">
<div class="ww-result-label">MODELED CHANGE</div>
<div class="ww-result-value">{result_value}</div>
<div class="ww-result-sub">{result_sub}</div>
</div>
""",
            unsafe_allow_html=True,
        )

        metric1, metric2, metric3 = st.columns(3)

        with metric1:
            st.metric(
                "Baseline",
                f"{baseline:,.0f} gal",
            )

        with metric2:
            st.metric(
                "Proposed scenario",
                f"{scenario:,.0f} gal",
            )

        with metric3:
            st.metric(
                "Analysis period",
                f"{analysis['weeks']} weeks",
            )

        st.write("")

        st.subheader("Water-use comparison")

        chart_data = {
            "Baseline": baseline,
            "Proposed scenario": scenario,
        }

        st.bar_chart(
            chart_data,
            horizontal=True,
        )

        st.caption(
            "Modeled gallons over the selected analysis period."
        )

        st.divider()

        st.markdown(
            '<div class="ww-section-label">SENSITIVITY</div>',
            unsafe_allow_html=True,
        )

        st.subheader("How much does the assumption matter?")

        st.write(
            "The scenario application-depth assumption is varied by ±20% "
            "to show a simple sensitivity range."
        )

        sensitivity1, sensitivity2, sensitivity3 = st.columns(3)

        with sensitivity1:
            st.metric(
                "Low",
                f"{sensitivity['low_gallons']:,.0f} gal",
            )

        with sensitivity2:
            st.metric(
                "Central",
                f"{sensitivity['central_gallons']:,.0f} gal",
            )

        with sensitivity3:
            st.metric(
                "High",
                f"{sensitivity['high_gallons']:,.0f} gal",
            )

        st.caption(
            "This is a scenario sensitivity range, not a statistical "
            "confidence interval and not measured consumption."
        )
                # -------------------------------------------------
        # SCENARIO INSIGHTS
        # -------------------------------------------------

        st.markdown("#### Insights & cautions")

        result_insights = scenario_insights(
            baseline_gallons=baseline,
            scenario_gallons=scenario,
            baseline_events_per_week=analysis[
                "baseline_frequency"
            ],
            scenario_events_per_week=analysis[
                "scenario_frequency"
            ],
        )

        for item in result_insights:

            if item["level"] == "success":
                st.success(item["message"])

            elif item["level"] == "warning":
                st.warning(item["message"])

            else:
                st.info(item["message"])
        st.divider()

        st.markdown(
            '<div class="ww-section-label">OPTIONS TO INVESTIGATE</div>',
            unsafe_allow_html=True,
        )

        st.subheader("Conservation-action ranking")

        st.write(
            "The ranking below responds to the priorities selected in "
            "the Plan scenario tab."
        )

        for rank, (action, score) in enumerate(
            ranking,
            start=1,
        ):

            st.markdown(
                f"""
<div class="ww-rank">
<div class="ww-rank-number">RANK #{rank}</div>
<div class="ww-rank-name">{action}</div>
<div class="ww-rank-score">Priority score · {score:.3f}</div>
</div>
""",
                unsafe_allow_html=True,
            )

        st.warning(
            "The action criteria are illustrative. This ranking demonstrates "
            "transparent multi-criteria decision support and is not an "
            "official watering or landscaping recommendation."
        )

        st.divider()
                # -------------------------------------------------
        # SAVE SCENARIO TO CLOUD
        # -------------------------------------------------

        if user is None:
            st.info(
                "Create an account or sign in above to save this scenario. "
                "You can still use the planner and download its results here."
            )
        else:
            st.markdown(
                '<div class="ww-section-label">SAVE TO YOUR ACCOUNT</div>',
                unsafe_allow_html=True,
            )
            st.subheader("Save this scenario")
            st.write(
                "Save this analysis to your WaterWise account "
                "so you can review and compare it later."
            )
            scenario_name = st.text_input(
                "Scenario name",
                placeholder="Example: Backyard summer plan",
                key="scenario_name",
            )

            if st.button("Save scenario", key="save_scenario_button"):
                try:
                    user_id = get_current_user_id()
                    if user_id is None:
                        st.error(
                            "Your login session could not be verified. "
                            "Please sign in again."
                        )
                    elif not scenario_name.strip():
                        st.warning("Enter a name for this scenario.")
                    elif scenario_name_exists(scenario_name):
                        st.warning(
                            f"A scenario named '{scenario_name.strip()}' "
                            "already exists. Choose a different name."
                        )
                    else:
                        saved_record = save_scenario(
                            user_id=user_id,
                            scenario_name=scenario_name,
                            analysis=analysis,
                        )
                        st.success(
                            f"'{saved_record['scenario_name']}' "
                            "was saved to your WaterWise account."
                        )
                except Exception as exc:
                    st.error(f"Scenario could not be saved: {exc}")

        st.divider()
        # -------------------------------------------------
        # CSV EXPORT
        # -------------------------------------------------

        csv_buffer = io.StringIO()
        writer = csv.writer(csv_buffer)

        writer.writerow(
            [
                "field",
                "value",
                "unit_or_note",
            ]
        )

        export_rows = [
            (
                "landscape_area",
                analysis["area_ft2"],
                "ft2",
            ),
            (
                "landscape_type",
                analysis["landscape_type"],
                "descriptive",
            ),
            (
                "analysis_duration",
                analysis["weeks"],
                "weeks",
            ),
            (
                "baseline_depth",
                analysis["baseline_depth"],
                "inches/event",
            ),
            (
                "baseline_frequency",
                analysis["baseline_frequency"],
                "events/week",
            ),
            (
                "scenario_depth",
                analysis["scenario_depth"],
                "inches/event",
            ),
            (
                "scenario_frequency",
                analysis["scenario_frequency"],
                "events/week",
            ),
            (
                "modeled_baseline",
                baseline,
                "gallons",
            ),
            (
                "modeled_scenario",
                scenario,
                "gallons",
            ),
            (
                "modeled_difference",
                difference,
                "gallons",
            ),
            (
                "percentage_change",
                percentage if percentage is not None else "",
                "percent",
            ),
            (
                "sensitivity_low",
                sensitivity["low_gallons"],
                "gallons",
            ),
            (
                "sensitivity_central",
                sensitivity["central_gallons"],
                "gallons",
            ),
            (
                "sensitivity_high",
                sensitivity["high_gallons"],
                "gallons",
            ),
            (
                "water_priority",
                analysis["water_weight"],
                "raw user weight",
            ),
            (
                "cost_priority",
                analysis["cost_weight"],
                "raw user weight",
            ),
            (
                "plant_health_priority",
                analysis["plant_health_weight"],
                "raw user weight",
            ),
        ]

        writer.writerows(export_rows)

        st.download_button(
            "Download scenario results (.csv)",
            data=csv_buffer.getvalue(),
            file_name="waterwise_scenario.csv",
            mime="text/csv",
            use_container_width=True,
        )


# =========================================================
# TAB 3 — MY SCENARIOS
# =========================================================

with history_tab:
    if user is None:
        st.info("Sign in or create an account to view and compare your saved scenarios.")
    else:

        st.markdown(
            '<div class="ww-section-label">YOUR SAVED ANALYSES</div>',
            unsafe_allow_html=True,
        )

        st.subheader("My scenarios")

        st.write(
            "Review scenarios you have saved to your WaterWise account."
        )
        st.markdown(
            '<div class="ww-section-label">COMPARE</div>',
            unsafe_allow_html=True,
        )

        st.subheader("Compare saved scenarios")

        st.caption(
            "Select two saved analyses to compare their assumptions "
            "and modeled results."
        )
        selected_scenario = st.session_state.get(
            "selected_scenario"
        )

        if selected_scenario is not None:

            st.markdown(
                '<div class="ww-section-label">OPEN SCENARIO</div>',
                unsafe_allow_html=True,
            )

            st.subheader(
                selected_scenario["scenario_name"]
            )

            st.caption(
                f"{selected_scenario['landscape_type']} · "
                f"{selected_scenario['landscape_area_ft2']:,.0f} ft² · "
                f"{selected_scenario['analysis_weeks']} weeks"
            )

            open_col1, open_col2 = st.columns(2)

            with open_col1:
                st.markdown("#### Current baseline")

                st.metric(
                    "Modeled water use",
                    f"{selected_scenario['baseline_gallons']:,.0f} gal",
                )

                st.caption(
                    f"{selected_scenario['baseline_depth_inches']:.2f} "
                    "in/event · "
                    f"{selected_scenario['baseline_events_per_week']:.0f} "
                    "events/week"
                )

            with open_col2:
                st.markdown("#### Proposed scenario")

                st.metric(
                    "Modeled water use",
                    f"{selected_scenario['scenario_gallons']:,.0f} gal",
                )

                st.caption(
                    f"{selected_scenario['scenario_depth_inches']:.2f} "
                    "in/event · "
                    f"{selected_scenario['scenario_events_per_week']:.0f} "
                    "events/week"
                )

            st.markdown("#### Modeled change")

            percentage = selected_scenario.get(
                "percentage_change"
            )

            difference = selected_scenario.get(
                "modeled_difference_gallons"
            )

            change_col1, change_col2 = st.columns(2)

            with change_col1:
                st.metric(
                    "Difference",
                    f"{difference:,.0f} gal",
                )

            with change_col2:
                if percentage is not None:
                    st.metric(
                        "Percentage change",
                        f"{percentage:.1f}%",
                    )

            st.markdown("#### Scenario sensitivity")

            sensitivity_col1, sensitivity_col2, sensitivity_col3 = (
                st.columns(3)
            )

            with sensitivity_col1:
                st.metric(
                    "Low",
                    f"{selected_scenario['sensitivity_low_gallons']:,.0f} gal",
                )

            with sensitivity_col2:
                st.metric(
                    "Central",
                    f"{selected_scenario['sensitivity_central_gallons']:,.0f} gal",
                )

            with sensitivity_col3:
                st.metric(
                    "High",
                    f"{selected_scenario['sensitivity_high_gallons']:,.0f} gal",
                )

            reuse_col1, reuse_col2 = st.columns(2)

            with reuse_col1:

                if st.button(
                    "Use as new scenario",
                    key="reuse_selected_scenario",
                    type="primary",
                    use_container_width=True,
                ):

                    st.session_state.pending_scenario_reuse = {
                        "area_ft2": float(
                            selected_scenario["landscape_area_ft2"]
                        ),
                        "landscape_type": selected_scenario[
                            "landscape_type"
                        ],
                        "weeks": int(
                            selected_scenario["analysis_weeks"]
                        ),
                        "baseline_depth": float(
                            selected_scenario["baseline_depth_inches"]
                        ),
                        "baseline_frequency": float(
                            selected_scenario["baseline_events_per_week"]
                        ),
                        "scenario_depth": float(
                            selected_scenario["scenario_depth_inches"]
                        ),
                        "scenario_frequency": float(
                            selected_scenario["scenario_events_per_week"]
                        ),
                        "water_weight": int(
                            selected_scenario["water_weight"]
                        ),
                        "cost_weight": int(
                            selected_scenario["cost_weight"]
                        ),
                        "plant_health_weight": int(
                            selected_scenario["plant_health_weight"]
                        ),
                    }

                    st.session_state.selected_scenario = None
                    st.rerun()

            with reuse_col2:

                if st.button(
                    "Close scenario",
                    key="close_selected_scenario",
                    use_container_width=True,
                ):
                    st.session_state.selected_scenario = None
                    st.rerun()


            st.divider()
        try:
            saved_scenarios = list_scenarios()

        except Exception as exc:
            saved_scenarios = []

            st.error(
                f"Saved scenarios could not be loaded: {exc}"
            )
        # -----------------------------------------------------
        # SCENARIO COMPARISON SELECTORS
        # -----------------------------------------------------

        if len(saved_scenarios) >= 2:

            scenario_options = {
                f"{record['scenario_name']} · #{record['id']}": record
                for record in saved_scenarios
            }

            option_names = list(
                scenario_options.keys()
            )

            compare_col1, compare_col2 = st.columns(2)

            with compare_col1:
                compare_name_a = st.selectbox(
                    "Scenario A",
                    option_names,
                    index=0,
                    key="compare_scenario_a",
                )

            with compare_col2:
                compare_name_b = st.selectbox(
                    "Scenario B",
                    option_names,
                    index=1,
                    key="compare_scenario_b",
                )

            scenario_a = scenario_options[
                compare_name_a
            ]

            scenario_b = scenario_options[
                compare_name_b
            ]

            if scenario_a["id"] == scenario_b["id"]:
                st.warning(
                    "Choose two different scenarios to compare."
                )

            else:
                st.success(
                    "Two scenarios selected. "
                    "Comparison is ready."
                )
            st.markdown("### Comparison")

            comparison_left, comparison_right = st.columns(2)

                # =============================================
                # SCENARIO A
                # =============================================

            with comparison_left:

                    st.markdown(
                        f"#### {scenario_a['scenario_name']}"
                    )

                    st.caption(
                        f"{scenario_a['landscape_type']} · "
                        f"{scenario_a['landscape_area_ft2']:,.0f} ft² · "
                        f"{scenario_a['analysis_weeks']} weeks"
                    )

                    st.metric(
                        "Baseline water use",
                        f"{scenario_a['baseline_gallons']:,.0f} gal",
                    )

                    st.metric(
                        "Proposed water use",
                        f"{scenario_a['scenario_gallons']:,.0f} gal",
                    )

                    st.metric(
                        "Modeled change",
                        f"{scenario_a['percentage_change']:.1f}%",
                    )

                    st.caption(
                        "Current watering · "
                        f"{scenario_a['baseline_depth_inches']:.2f} in/event · "
                        f"{scenario_a['baseline_events_per_week']:.0f}/week"
                    )

                    st.caption(
                        "Proposed watering · "
                        f"{scenario_a['scenario_depth_inches']:.2f} in/event · "
                        f"{scenario_a['scenario_events_per_week']:.0f}/week"
                    )

                # =============================================
                # SCENARIO B
                # =============================================

            with comparison_right:

                    st.markdown(
                        f"#### {scenario_b['scenario_name']}"
                    )

                    st.caption(
                        f"{scenario_b['landscape_type']} · "
                        f"{scenario_b['landscape_area_ft2']:,.0f} ft² · "
                        f"{scenario_b['analysis_weeks']} weeks"
                    )

                    st.metric(
                        "Baseline water use",
                        f"{scenario_b['baseline_gallons']:,.0f} gal",
                    )

                    st.metric(
                        "Proposed water use",
                        f"{scenario_b['scenario_gallons']:,.0f} gal",
                    )

                    st.metric(
                        "Modeled change",
                        f"{scenario_b['percentage_change']:.1f}%",
                    )

                    st.caption(
                        "Current watering · "
                        f"{scenario_b['baseline_depth_inches']:.2f} in/event · "
                        f"{scenario_b['baseline_events_per_week']:.0f}/week"
                    )

                    st.caption(
                        "Proposed watering · "
                        f"{scenario_b['scenario_depth_inches']:.2f} in/event · "
                        f"{scenario_b['scenario_events_per_week']:.0f}/week"
                    )

            st.markdown("#### Sensitivity")

            sensitivity_a, sensitivity_b = st.columns(2)

            with sensitivity_a:
                    st.caption(
                        f"{scenario_a['scenario_name']} · "
                        f"{scenario_a['sensitivity_low_gallons']:,.0f} – "
                        f"{scenario_a['sensitivity_high_gallons']:,.0f} gal"
                    )

            with sensitivity_b:
                    st.caption(
                        f"{scenario_b['scenario_name']} · "
                        f"{scenario_b['sensitivity_low_gallons']:,.0f} – "
                        f"{scenario_b['sensitivity_high_gallons']:,.0f} gal"
                    )

                    # -----------------------------------------------------
            # COMPARISON INSIGHTS
            # -----------------------------------------------------

            st.markdown("#### Insights & cautions")

            comparison_message = comparison_insight(
                name_a=scenario_a["scenario_name"],
                percentage_a=scenario_a["percentage_change"],
                name_b=scenario_b["scenario_name"],
                percentage_b=scenario_b["percentage_change"],
            )

            if comparison_message is not None:
                st.info(comparison_message)

            insights_a = scenario_insights(
                baseline_gallons=scenario_a["baseline_gallons"],
                scenario_gallons=scenario_a["scenario_gallons"],
                baseline_events_per_week=scenario_a[
                    "baseline_events_per_week"
                ],
                scenario_events_per_week=scenario_a[
                    "scenario_events_per_week"
                ],
            )

            insights_b = scenario_insights(
                baseline_gallons=scenario_b["baseline_gallons"],
                scenario_gallons=scenario_b["scenario_gallons"],
                baseline_events_per_week=scenario_b[
                    "baseline_events_per_week"
                ],
                scenario_events_per_week=scenario_b[
                    "scenario_events_per_week"
                ],
            )

            insight_col1, insight_col2 = st.columns(2)

            with insight_col1:

                st.markdown(
                    f"**{scenario_a['scenario_name']}**"
                )

                for item in insights_a:

                    if item["level"] == "success":
                        st.success(item["message"])

                    elif item["level"] == "warning":
                        st.warning(item["message"])

                    else:
                        st.info(item["message"])

            with insight_col2:

                st.markdown(
                    f"**{scenario_b['scenario_name']}**"
                )

                for item in insights_b:

                    if item["level"] == "success":
                        st.success(item["message"])

                    elif item["level"] == "warning":
                        st.warning(item["message"])

                    else:
                        st.info(item["message"])

            st.divider()

        elif len(saved_scenarios) == 1:

            st.info(
                "Save at least one more scenario to enable comparison."
            )
        if not saved_scenarios:

            st.markdown(
                """
    <div class="ww-card">
    <div class="ww-card-title">No saved scenarios yet</div>
    <div class="ww-card-copy">
    Analyze a scenario and save it from the Results tab.
    Your saved analyses will appear here.
    </div>
    </div>
    """,
                unsafe_allow_html=True,
            )

        else:

            st.caption(
                f"{len(saved_scenarios)} saved scenario"
                f"{'' if len(saved_scenarios) == 1 else 's'}"
            )

            for scenario_record in saved_scenarios:

                scenario_id = scenario_record["id"]
                scenario_name = scenario_record["scenario_name"]

                baseline_gallons = (
                    scenario_record.get("baseline_gallons") or 0
                )

                scenario_gallons = (
                    scenario_record.get("scenario_gallons") or 0
                )

                difference = (
                    scenario_record.get(
                        "modeled_difference_gallons"
                    )
                    or 0
                )

                percentage = scenario_record.get(
                    "percentage_change"
                )

                created_at = scenario_record.get(
                    "created_at",
                    "",
                )

                st.markdown(
                    f"""
    <div class="ww-card">
    <div class="ww-section-label">SAVED SCENARIO</div>
    <div class="ww-card-title">{scenario_name}</div>
    <div class="ww-card-copy">
    Saved {created_at[:10] if created_at else "—"}
    </div>
    </div>
    """,
                    unsafe_allow_html=True,
                )

                history_metric1, history_metric2, history_metric3 = (
                    st.columns(3)
                )

                with history_metric1:
                    st.metric(
                        "Baseline",
                        f"{baseline_gallons:,.0f} gal",
                    )

                with history_metric2:
                    st.metric(
                        "Scenario",
                        f"{scenario_gallons:,.0f} gal",
                    )

                with history_metric3:

                    if percentage is not None:
                        st.metric(
                            "Modeled change",
                            f"{percentage:.1f}%",
                        )

                    else:
                        st.metric(
                            "Modeled difference",
                            f"{difference:,.0f} gal",
                        )

                st.caption(
                    f"{scenario_record['landscape_type']} · "
                    f"{scenario_record['landscape_area_ft2']:,.0f} ft² · "
                    f"{scenario_record['analysis_weeks']} weeks"
                )
                action_col1, action_col2 = st.columns(2)

                # ---------------------------------------------
                # OPEN SAVED SCENARIO
                # ---------------------------------------------

                with action_col1:

                    if st.button(
                        "Open scenario",
                        key=f"open_scenario_{scenario_id}",
                        use_container_width=True,
                    ):

                        try:
                            selected = get_scenario(
                                scenario_id
                            )

                            if selected is None:
                                st.error(
                                    "Scenario could not be found."
                                )

                            else:
                                st.session_state.selected_scenario = (
                                    selected
                                )

                                st.success(
                                    f"Opened '{scenario_name}'."
                                )

                        except Exception as exc:
                            st.error(
                                f"Scenario could not be opened: {exc}"
                            )
                with action_col2:

                    if st.button(
                        "Delete",
                        key=f"delete_scenario_{scenario_id}",
                        use_container_width=True,
                    ):
                        st.session_state.scenario_pending_delete = scenario_id
                        st.rerun()

                # ---------------------------------------------
                # DELETE CONFIRMATION
                # ---------------------------------------------

                if (
                    st.session_state.scenario_pending_delete
                    == scenario_id
                ):

                    st.warning(
                        f"Delete '{scenario_name}'? "
                        "This action cannot be undone."
                    )

                    confirm_col1, confirm_col2 = st.columns(2)

                    with confirm_col1:

                        if st.button(
                            "Cancel",
                            key=f"cancel_delete_{scenario_id}",
                            use_container_width=True,
                        ):
                            st.session_state.scenario_pending_delete = None
                            st.rerun()

                    with confirm_col2:

                        if st.button(
                            "Yes, delete",
                            key=f"confirm_delete_{scenario_id}",
                            type="primary",
                            use_container_width=True,
                        ):

                            try:
                                deleted = delete_scenario(
                                    scenario_id
                                )

                                if deleted:
                                    st.session_state.scenario_pending_delete = None

                                    if (
                                        st.session_state.selected_scenario
                                        is not None
                                        and st.session_state.selected_scenario.get("id")
                                        == scenario_id
                                    ):
                                        st.session_state.selected_scenario = None

                                    st.rerun()

                                else:
                                    st.error(
                                        "Scenario could not be deleted."
                                    )

                            except Exception as exc:
                                st.error(
                                    f"Scenario could not be deleted: {exc}"
                                )

                st.divider()
            
# =========================================================
# TAB 4 — METHOD & LIMITATIONS
# =========================================================

with method_tab:

    st.markdown(
        '<div class="ww-section-label">TRANSPARENT BY DESIGN</div>',
        unsafe_allow_html=True,
    )

    st.subheader("How WaterWise calculates water use")

    st.markdown(
        """
<div class="ww-card">
<div class="ww-card-title">Core equation</div>
<div class="ww-card-copy">
Modeled water use = landscape area × application depth ×
0.623 × watering events per week × number of weeks.
</div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.code(
        "gallons = area_ft² × depth_inches × 0.623 "
        "× events_per_week × weeks"
    )

    st.write(
        "**0.623** converts one inch of water applied over one "
        "square foot to approximately 0.623 gallons."
    )

    st.subheader("What the priority score means")

    st.write(
        "The conservation-action ranking combines normalized "
        "water-reduction, lower-cost, and plant-health criteria "
        "using the priorities selected by the user."
    )

    st.write(
        "The weights express user preferences. They are not "
        "scientifically established universal priorities."
    )

    st.info(
        "The action-level cost and plant-health criteria in this "
        "prototype are illustrative. They should not be interpreted "
        "as measured or validated values."
    )

    st.subheader("Sensitivity")

    st.write(
        "WaterWise varies the proposed application-depth assumption "
        "by ±20% and recalculates modeled water use. The resulting "
        "low / central / high values are a scenario sensitivity range."
    )

    st.write(
        "They are **not** a statistical confidence interval."
    )

    st.subheader("Important limitations")

    st.write(
        """
Actual outdoor water use can differ because of:

- weather and precipitation;
- irrigation-system efficiency;
- soil characteristics;
- plant species and maturity;
- shade and slope;
- microclimate;
- irrigation scheduling;
- equipment condition;
- local watering restrictions.

WaterWise does not currently use utility-meter data, live weather,
live evapotranspiration feeds, irrigation-controller data, parcel-level
measurements, or a validated plant-water-demand model.
"""
    )

    st.warning(
        "WaterWise is a decision-support prototype. Its outputs are "
        "modeled estimates, not measured consumption, guaranteed savings, "
        "utility-bill predictions, or official watering recommendations."
    )


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "WaterWise · Transparent outdoor water-conservation scenario planning · "
    "Modeled estimates for exploration and decision support."
)
