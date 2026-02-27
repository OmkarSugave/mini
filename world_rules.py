import random
import math


# -----------------------------------
# Utility Growth Functions
# -----------------------------------

def grow_skill(current, rate=0.3):
    """
    Non-linear skill growth with diminishing returns.
    Slows as skill approaches 10.
    """
    return current + rate * (1 - current / 10)


def logistic_probability(value, threshold, sharpness=1.0):
    """
    Smooth logistic probability curve.
    """
    return 1 / (1 + math.exp(-sharpness * (value - threshold)))


# -----------------------------------
# Daily Action Effects
# -----------------------------------

def apply_action(state, action):

    if action == "study":
        state.ai_knowledge = grow_skill(state.ai_knowledge, 0.35)
        state.math = grow_skill(state.math, 0.25)

        state.energy -= 1
        state.adjust_stress(0.4)

    elif action == "build_project":
        state.programming = grow_skill(state.programming, 0.4)
        state.business = grow_skill(state.business, 0.2)

        state.projects_completed += 1
        state.money += 20000

        state.energy -= 1.5
        state.adjust_stress(0.6)

    elif action == "network":
        state.communication = grow_skill(state.communication, 0.3)

        state.network_connections += 2
        state.reputation += 1

        state.energy -= 1
        state.adjust_stress(0.3)

    elif action == "rest":
        state.energy += 2
        state.adjust_stress(-1)

    # -----------------------------------
    # Energy-Stress Feedback Loop
    # -----------------------------------

    if state.energy < 3:
        state.adjust_stress(0.5)

    if state.stress > 7:
        state.energy -= 0.5

    # Clamp energy and stress
    state.energy = max(0, min(state.energy, 10))
    state.stress = max(0, min(state.stress, 10))

    return state


# -----------------------------------
# Milestone Events (Environment Aware)
# -----------------------------------

def check_milestones(state, environment="Stable"):

    env_job_modifier = 1.0
    env_startup_modifier = 1.0
    env_academic_modifier = 1.0

    if environment == "Recession":
        env_job_modifier = 0.6
        env_startup_modifier = 0.5

    elif environment == "AI_Boom":
        env_job_modifier = 1.4
        env_startup_modifier = 1.3
        env_academic_modifier = 1.2

    elif environment == "Funding_Winter":
        env_startup_modifier = 0.6

    # ---------------- Job Offer ----------------

    job_score = state.ai_knowledge + 0.5 * state.projects_completed
    job_prob = logistic_probability(job_score, threshold=10, sharpness=0.4)
    job_prob *= env_job_modifier

    if random.random() < min(job_prob, 1):
        state.job_offers += 1
        state.money += 600000
        state.reputation += 3

    # ---------------- Startup Success ----------------

    startup_score = state.network_connections * 0.3 + state.business
    startup_prob = logistic_probability(startup_score, threshold=12, sharpness=0.5)
    startup_prob *= env_startup_modifier

    if random.random() < min(startup_prob, 1):
        state.money += 2000000
        state.reputation += 8
        state.career_level += 1

    # ---------------- Academic Recognition ----------------

    academic_score = state.math + state.ai_knowledge
    academic_prob = logistic_probability(academic_score, threshold=14, sharpness=0.4)
    academic_prob *= env_academic_modifier

    if random.random() < min(academic_prob, 1):
        state.reputation += 5
        state.career_level += 1

    return state


# -----------------------------------
# Yearly Evaluation
# -----------------------------------

def yearly_evaluation(state):

    # Structured promotions

    if state.ai_knowledge > 7 and state.projects_completed > 8:
        state.career_level += 1
        state.money += 800000

    if state.network_connections > 40 and state.business > 6:
        state.career_level += 1
        state.money += 1500000

    # Burnout Detection
    if state.stress > 8 and state.energy < 2:
        state.burnout = True

    state.years_passed += 1

    return state