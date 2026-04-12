import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import random
import numpy as np
import seaborn as sns

from create_user import create_user
from create_agents import create_parallel_agents
from monte_carlo import run_monte_carlo
from simulator import run_simulation
from trainer import train_agent

# 🔥 NEW IMPORTS
from real_trainer import train_real_model, predict_career
from evaluation import evaluate_model, normalize_confusion_matrix

# -----------------------------------
# CONTROL RANDOMNESS
# -----------------------------------
random.seed(42)
np.random.seed(42)

st.set_page_config(page_title="AI Parallel Self", layout="wide")

st.title("AI Parallel Self — Hybrid Career Intelligence System")
st.write("RL + Neural Model + Real Data + Explainable AI")

# -----------------------------------
# INPUT
# -----------------------------------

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

st.header("3️⃣ Age & Career Preferences")

age = st.slider("Your Age", 15, 50, 20)

career_choices = []
for i in range(6):
    c = st.text_input(f"Career Option {i+1}")
    if c:
        career_choices.append(c)

st.header("4️⃣ Behavioral Intelligence")

col5, col6 = st.columns(2)

with col5:
    emotional_stability = st.slider("Emotional Stability", 0, 10, 5)

with col6:
    decision_making = st.slider("Decision Confidence", 0, 10, 5)

st.header("5️⃣ Lifestyle")

free_hours = st.slider("Hours per Day", 1, 12, 4)
hobby = st.selectbox("Hobby", ["Technical", "Creative", "Social", "Fitness"])

years = st.slider("Years to Simulate", 1, 5, 3)
runs = st.slider("Monte Carlo Runs", 20, 150, 80)

use_llm = st.checkbox("Enable LLM", value=False)

# -----------------------------------
# USER BUILDER
# -----------------------------------

def build_user():
    return create_user(
        programming, math, communication, business,
        ai_knowledge, discipline, consistency,
        risk_taking, focus, free_hours,
        hobby, stress_tolerance,
        age, career_choices,
        emotional_stability, decision_making
    )

# -----------------------------------
# RL TRAINING
# -----------------------------------

trained_agents = None

if st.button("Train AI Agents (Neural RL)"):
    user = build_user()
    agents = create_parallel_agents(user)

    trained_agents = [train_agent(a, episodes=100) for a in agents]

    st.success("✅ Neural Training Completed")

# -----------------------------------
# REAL DATA EVALUATION
# -----------------------------------

st.header("📊 Real Dataset Training & Evaluation")

if st.button("Train & Evaluate on Real Dataset"):

    model, acc, y_test, preds = train_real_model()
    results = evaluate_model(y_test, preds)

    st.success(f"Accuracy: {round(results['accuracy']*100, 2)}%")

    cm = normalize_confusion_matrix(results["confusion_matrix"])

    fig, ax = plt.subplots()
    sns.heatmap(cm, annot=True, cmap="Blues", fmt=".2f", ax=ax)
    st.pyplot(fig)

# -----------------------------------
# RUN SIMULATION
# -----------------------------------

if st.button("Run Simulation"):

    user = build_user()

    if trained_agents:
        agents = trained_agents
    else:
        agents = [train_agent(a, episodes=80) for a in create_parallel_agents(user)]

    results = []

    for agent in agents:
        stats = run_monte_carlo(agent, years=years, runs=runs)

        results.append({
            "Path": agent.name,
            "Expected Money": stats["expected_money"],
            "Risk": stats["money_std"],
            "Burnout": stats["burnout_probability"]
        })

    df = pd.DataFrame(results)

    # ₹ FORMAT
    df["₹/year"] = df["Expected Money"].apply(lambda x: f"₹{int(x):,}")

    # RL SCORE
    df["RL Score"] = df["Expected Money"] / df["Expected Money"].max()

    # -----------------------------------
    # 🔥 REAL MODEL PREDICTION
    # -----------------------------------

    model, _, _, _ = train_real_model()

    user_features = [
        programming, math, communication,
        business, ai_knowledge,
        discipline, consistency,
        risk_taking, focus
    ]

    prob_dict = predict_career(model, user_features)

    df["Real Score"] = df["Path"].apply(lambda x: prob_dict.get(x, 0))

    # -----------------------------------
    # 🔥 HYBRID SCORE
    # -----------------------------------

    w1, w2 = 0.6, 0.4

    df["Hybrid Score"] = (
        w1 * df["RL Score"] +
        w2 * df["Real Score"]
    )

    # -----------------------------------
    # 🔥 REJECTION SYSTEM
    # -----------------------------------

    best = df.sort_values("Hybrid Score", ascending=False).iloc[0]

    THRESHOLD = 0.4

    if best["Hybrid Score"] < THRESHOLD:

        st.error("❌ No strong career match found")

        st.header("🔍 Suggested Alternatives")

        if programming > 7:
            st.write("👉 AI Engineer / Developer")

        if communication > 7:
            st.write("👉 Management / Consulting")

        if risk_taking > 7:
            st.write("👉 Startup Founder")

        if math > 7:
            st.write("👉 Research / Academia")

        st.stop()

    # -----------------------------------
    # OUTPUT
    # -----------------------------------

    st.header("📊 Hybrid Career Analysis")

    st.dataframe(df[[
        "Path", "₹/year", "RL Score",
        "Real Score", "Hybrid Score"
    ]])

    confidence = round(best["Hybrid Score"] * 100, 2)

    st.success(f"🎯 Recommended Career: {best['Path']}")
    st.write(f"Confidence Score: {confidence}%")

    # -----------------------------------
    # EXPLANATION
    # -----------------------------------

    st.header("🧠 Why this career?")

    st.write("✔ Based on simulation + real-world data")
    st.write("✔ Balanced performance across risk, growth, stability")

    # -----------------------------------
    # GRAPH
    # -----------------------------------

    fig, ax = plt.subplots()
    ax.bar(df["Path"], df["Hybrid Score"])
    ax.set_title("Hybrid Career Score")
    st.pyplot(fig)

    # -----------------------------------
    # LLM
    # -----------------------------------

    if use_llm:
        st.header("🧠 Strategic Simulation")

        for agent in agents:
            final = run_simulation(agent, years=years, use_llm=True)
            st.write(agent.name, "→ Level:", final.career_level)