# trainer.py

import copy
from simulator import run_simulation


def train_agent(agent, episodes=50, years=3):
    """
    Train agent using multiple simulation episodes
    (DQN version — no Q-table)
    """

    for ep in range(episodes):

        # Reset agent (deep copy)
        agent_copy = copy.deepcopy(agent)

        # Run simulation (this updates NN weights)
        run_simulation(agent_copy, years=years)

        # 🔥 Copy learned weights back
        agent.weights = agent_copy.weights
        agent.bias = agent_copy.bias

    return agent