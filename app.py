import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import copy

from create_user import create_user
from create_agents import create_parallel_agents
from monte_carlo import run_monte_carlo
from simulator import run_simulation


st.set_page_config(page_title="AI Parallel Self", layout="wide")

st.title("AI Parallel Self — Adaptive Career Simulation Engine")
st.write(
    "Multi-year Monte Carlo risk-return modeling with adaptive psychology "
    "and optional AI strategic thinking."
)


# ----------------------------------------------------
# USER INPUT SECTION
# ----------------------------------------------------

st.header("1️⃣ Skills (0–10)")

col1, col2 = st.columns(2)

with col1:
    programming = st.slider("Programming", 0, 10, 4)
    math = st.slider("Math", 0, 10, 3)
    ai_knowledge = st.slider("AI Knowledge", 0, 10, 3)

with col2:
    communication = st.slider("Communication", 0, 10, 5)
    business = st.slider("Business", 0, 10, 2)


st.header("2️⃣ Behavioral Traits")

col3, col4 = st.columns(2)

with col3:
    discipline = st.slider("Discipline", 0, 10, 5)
    consistency = st.slider("Consistency", 0, 10, 5)
    focus = st.slider("Focus", 0, 10, 5)

with col4:
    risk_taking = st.slider("Risk Taking", 0, 10, 5)
    stress_tolerance = st.slider("Stress Tolerance", 0, 10, 5)


st.header("3️⃣ Lifestyle")

free_hours = st.slider("Hours per Day You Can Dedicate", 1, 12, 4)

hobby = st.selectbox(
    "Primary Hobby",
    ["Technical", "Creative", "Social", "Fitness"]
)

years = st.slider("Years to Simulate", 1, 5, 3)
runs = st.slider("Monte Carlo Runs", 10, 100, 40)

use_llm = st.checkbox(
    "Enable AI Weekly Strategic Thinking (LLM - Single Run Only)",
    value=False
)


# ----------------------------------------------------
# RUN SIMULATION
# ----------------------------------------------------

if st.button("Run Simulation"):

    # ------------------------------
    # Create User
    # ------------------------------
    user = create_user(
        programming,
        math,
        communication,
        business,
        ai_knowledge,
        discipline,
        consistency,
        risk_taking,
        focus,
        free_hours,
        hobby,
        stress_tolerance
    )

    agents = create_parallel_agents(user)

    # ------------------------------------------------
    # MONTE CARLO RISK ANALYSIS (LLM DISABLED)
    # ------------------------------------------------

    results = []

    for agent in agents:
        stats = run_monte_carlo(
            agent,
            years=years,
            runs=runs
        )

        results.append({
            "Path": agent.name,
            "Expected Money": stats["expected_money"],
            "Risk (Std Dev)": stats["money_std"],
            "Burnout Probability": stats["burnout_probability"]
        })

    df = pd.DataFrame(results)

    st.header("📊 Risk vs Return Analysis (Monte Carlo)")
    st.dataframe(df, use_container_width=True)

    # ------------------------------------------------
    # ADAPTIVE RISK WEIGHTING
    # ------------------------------------------------

    risk_pref = risk_taking / 10
    stress_pref = stress_tolerance / 10

    risk_penalty_weight = 1 - risk_pref
    burnout_penalty_weight = 1 - stress_pref

    df["Risk Adjusted Score"] = (
        df["Expected Money"]
        - risk_penalty_weight * df["Risk (Std Dev)"]
        - burnout_penalty_weight * 1_000_000 * df["Burnout Probability"]
    )

    best_path = df.sort_values(
        "Risk Adjusted Score",
        ascending=False
    ).iloc[0]

    st.success(f"🎯 Recommended Path: {best_path['Path']}")

    # ------------------------------------------------
    # VISUALIZATION
    # ------------------------------------------------

    colA, colB = st.columns(2)

    with colA:
        fig1, ax1 = plt.subplots()
        ax1.bar(df["Path"], df["Expected Money"])
        ax1.set_title("Expected Return")
        st.pyplot(fig1)

    with colB:
        fig2, ax2 = plt.subplots()
        ax2.bar(df["Path"], df["Risk (Std Dev)"])
        ax2.set_title("Risk (Volatility)")
        st.pyplot(fig2)

    fig3, ax3 = plt.subplots()
    ax3.bar(df["Path"], df["Burnout Probability"])
    ax3.set_title("Burnout Probability")
    st.pyplot(fig3)

    # ------------------------------------------------
    # OPTIONAL SINGLE RUN WITH LLM
    # ------------------------------------------------

    if use_llm:
        st.header("🧠 Single Strategic Run (LLM Enabled)")

        single_results = []

        for agent in create_parallel_agents(user):
            final_state = run_simulation(
                agent,
                years=years,
                use_llm=True
            )

            single_results.append({
                "Path": agent.name,
                "Final Money": final_state.money,
                "AI Knowledge": final_state.ai_knowledge,
                "Career Level": final_state.career_level,
                "Burnout": final_state.burnout
            })

        single_df = pd.DataFrame(single_results)
        st.dataframe(single_df, use_container_width=True)

    # ------------------------------------------------
    # SENSITIVITY ANALYSIS
    # ------------------------------------------------

    st.header("📈 Sensitivity Analysis")

    if st.button("Run Sensitivity Analysis"):

        traits = [
            "programming", "math", "communication",
            "business", "ai_knowledge",
            "discipline", "consistency",
            "risk_taking", "focus",
            "stress_tolerance"
        ]

        base_best_score = df["Risk Adjusted Score"].max()

        sensitivity_results = []

        for trait in traits:

            modified_user = copy.deepcopy(user)
            current_value = getattr(modified_user, trait)
            setattr(modified_user, trait, min(current_value + 1, 10))

            modified_agents = create_parallel_agents(modified_user)

            modified_results = []

            for agent in modified_agents:
                stats = run_monte_carlo(
                    agent,
                    years=years,
                    runs=20
                )

                modified_results.append({
                    "Expected Money": stats["expected_money"],
                    "Risk (Std Dev)": stats["money_std"],
                    "Burnout Probability": stats["burnout_probability"]
                })

            mod_df = pd.DataFrame(modified_results)

            mod_df["Risk Adjusted Score"] = (
                mod_df["Expected Money"]
                - risk_penalty_weight * mod_df["Risk (Std Dev)"]
                - burnout_penalty_weight * 1_000_000 * mod_df["Burnout Probability"]
            )

            sensitivity_results.append({
                "Trait": trait,
                "Impact on Expected Money":
                    round(mod_df["Expected Money"].mean() -
                          df["Expected Money"].mean(), 2),

                "Impact on Risk Adjusted Score":
                    round(mod_df["Risk Adjusted Score"].max() -
                          base_best_score, 2),

                "Impact on Burnout Probability":
                    round(mod_df["Burnout Probability"].mean() -
                          df["Burnout Probability"].mean(), 4)
            })

        sens_df = pd.DataFrame(sensitivity_results)
        sens_df = sens_df.sort_values(
            "Impact on Risk Adjusted Score",
            ascending=False
        )

        st.dataframe(sens_df, use_container_width=True)

        fig4, ax4 = plt.subplots()
        ax4.barh(
            sens_df["Trait"],
            sens_df["Impact on Risk Adjusted Score"]
        )
        ax4.set_title("Sensitivity (Risk Adjusted Score Impact)")
        ax4.invert_yaxis()
        st.pyplot(fig4)