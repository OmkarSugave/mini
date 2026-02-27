import copy
import numpy as np
from simulator import run_simulation


def run_monte_carlo(agent, years=3, runs=50):
    """
    Monte Carlo simulation engine.
    Runs multiple stochastic simulations and computes statistics.

    LLM is ALWAYS disabled here to prevent API explosion.
    """

    money_results = []
    burnout_results = []

    for _ in range(runs):

        # Clone agent to prevent state contamination
        agent_clone = copy.deepcopy(agent)

        final_state = run_simulation(
            agent_clone,
            years=years,
            use_llm=False  # Critical: disable LLM here
        )

        money_results.append(final_state.money)
        burnout_results.append(1 if final_state.burnout else 0)

    return {
        "expected_money": float(np.mean(money_results)),
        "money_std": float(np.std(money_results)),
        "burnout_probability": float(np.mean(burnout_results))
    }