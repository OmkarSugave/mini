# reward.py

def compute_reward(state, action):
    """
    Computes reward based on:
    - Skill growth
    - Stress management
    - Energy balance
    - Career progress
    """

    reward = 0

    # -----------------------------------
    # SKILL REWARD
    # -----------------------------------
    if action == "study":
        reward += state.ai_knowledge * 0.5
        reward += state.math * 0.3

    elif action == "build_project":
        reward += state.programming * 0.5
        reward += state.projects_completed * 0.2

    elif action == "network":
        reward += state.network_connections * 0.3
        reward += state.communication * 0.2

    # -----------------------------------
    # ENERGY BONUS
    # -----------------------------------
    reward += state.energy * 0.2

    # -----------------------------------
    # STRESS PENALTY
    # -----------------------------------
    reward -= state.stress * 0.5

    # -----------------------------------
    # EMOTIONAL BONUS
    # -----------------------------------
    reward += state.emotional_stability * 0.3

    # -----------------------------------
    # DECISION QUALITY BONUS
    # -----------------------------------
    reward += state.decision_making * 0.2

    # -----------------------------------
    # BURNOUT PENALTY
    # -----------------------------------
    if state.burnout:
        reward -= 20

    return reward