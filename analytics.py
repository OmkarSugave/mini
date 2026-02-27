import numpy as np


# -----------------------------------
# Divergence Analysis
# -----------------------------------

def calculate_divergence(agents):
    """
    Measures how far agents' final states diverge
    from each other in multi-dimensional space.
    """

    vectors = [agent.state.to_vector() for agent in agents]

    matrix = np.array(vectors)
    mean_vector = np.mean(matrix, axis=0)

    distances = np.linalg.norm(matrix - mean_vector, axis=1)

    return float(np.mean(distances))


# -----------------------------------
# Stability Index
# -----------------------------------

def stability_index(state):
    """
    Measures emotional stability.
    Higher energy and lower stress increase stability.
    """

    return max(0, (state.energy * 0.6) + ((10 - state.stress) * 0.4))


# -----------------------------------
# Success Score
# -----------------------------------

def success_score(state):
    """
    Composite success metric.
    Normalizes money and weighs career development.
    """

    money_score = state.money / 1_000_000  # scale to millions

    return (
        0.4 * money_score +
        0.25 * state.ai_knowledge +
        0.2 * state.reputation +
        0.15 * state.career_level
    )