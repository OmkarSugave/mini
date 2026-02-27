# sensitivity.py

import copy
import numpy as np
from monte_carlo import run_monte_carlo
from create_agents import create_parallel_agents


def run_sensitivity_analysis(base_user, years=3, runs=30, delta=1):

    traits = [
        "programming",
        "math",
        "communication",
        "business",
        "ai_knowledge",
        "discipline",
        "consistency",
        "risk_taking",
        "focus",
        "stress_tolerance"
    ]

    base_agents = create_parallel_agents(base_user)
    base_stats = [
        run_monte_carlo(agent, years, runs)["expected_money"]
        for agent in base_agents
    ]

    base_mean = np.mean(base_stats)

    impacts = []

    for trait in traits:

        modified_user = copy.deepcopy(base_user)

        current_value = getattr(modified_user, trait)
        setattr(modified_user, trait, min(current_value + delta, 10))

        modified_agents = create_parallel_agents(modified_user)

        modified_stats = [
            run_monte_carlo(agent, years, runs)["expected_money"]
            for agent in modified_agents
        ]

        modified_mean = np.mean(modified_stats)

        impact = modified_mean - base_mean

        impacts.append({
            "Trait": trait,
            "Impact on Expected Money": round(impact, 2)
        })

    return impacts
