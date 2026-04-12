from world_rules import apply_action, check_milestones, yearly_evaluation
from environment import Environment
from llm_brain import get_weekly_strategy
from reward import compute_reward


def run_simulation(agent, years=3, verbose=False, use_llm=False):

    env = Environment()
    current_env = "Stable"

    total_days = years * 365

    for day in range(1, total_days + 1):

        state = agent.state

        # -----------------------------------
        # 🔥 AGE-BASED PRODUCTIVITY
        # -----------------------------------
        if state.age < 20:
            productivity_factor = 0.9
        elif 20 <= state.age <= 30:
            productivity_factor = 1.1
        elif 30 < state.age <= 40:
            productivity_factor = 1.0
        else:
            productivity_factor = 0.8

        # -----------------------------------
        # 🔥 DECISION BOOST
        # -----------------------------------
        decision_bonus = 1 + (state.decision_making / 20)

        # -----------------------------------
        # 🔥 ACTION SELECTION (RL)
        # -----------------------------------
        action = agent.decide_action()

        # Optional LLM override
        if use_llm and day % 7 == 0:
            action = get_weekly_strategy(
                agent.name,
                agent.priorities,
                state
            )

        # -----------------------------------
        # APPLY ACTION
        # -----------------------------------
        state = apply_action(state, action)

        # -----------------------------------
        # 🔥 PRODUCTIVITY EFFECT
        # -----------------------------------
        if action in ["study", "build_project"]:
            state.ai_knowledge += 0.05 * productivity_factor * decision_bonus
            state.programming += 0.05 * productivity_factor

        if action == "network":
            state.network_connections += int(1 * decision_bonus)

        # -----------------------------------
        # 🔥 EMOTIONAL STABILITY EFFECT
        # -----------------------------------
        stress_reduction = state.emotional_stability / 15
        state.stress -= stress_reduction * 0.3

        # -----------------------------------
        # 🔥 STRESS → PERFORMANCE DROP
        # -----------------------------------
        if state.stress > 7:
            state.energy -= 0.5
            state.focus -= 0.2

        # -----------------------------------
        # 🔥 LOW ENERGY PENALTY
        # -----------------------------------
        if state.energy < 3:
            state.stress += 0.5

        # Clamp values
        state.energy = max(0, min(state.energy, 10))
        state.stress = max(0, min(state.stress, 10))
        state.focus = max(0, min(state.focus, 10))

        # -----------------------------------
        # APPLY MILESTONES
        # -----------------------------------
        state = check_milestones(state, current_env)

        # -----------------------------------
        # 🔥 REWARD (CORE RL)
        # -----------------------------------
        reward = compute_reward(state, action)

        # 🔥 LEARNING STEP (CRITICAL)
        agent.update_q(reward)

        # -----------------------------------
        # YEARLY UPDATE
        # -----------------------------------
        if day % 365 == 0:

            current_env = env.update_year()

            state = yearly_evaluation(state)

            # Environment effects
            if current_env == "Recession":
                state.money *= 0.8
                state.stress += 1

            elif current_env == "AI_Boom":
                state.ai_knowledge += 0.5

            elif current_env == "Funding_Winter":
                state.stress += 0.5

            if verbose:
                print("\n--------------------------")
                print(f"Year {state.years_passed}")
                print(f"Environment: {current_env}")
                print(f"Career Level: {state.career_level}")
                print(f"Stress: {round(state.stress, 2)}")
                print("--------------------------\n")

        # -----------------------------------
        # 🔥 ADVANCED BURNOUT CHECK
        # -----------------------------------
        if (
            state.stress > (8 - state.stress_tolerance / 2)
            and state.energy < 2
        ):
            state.burnout = True

        if state.burnout:
            if verbose:
                print(f"{agent.name} burned out")
            break

        agent.state = state

    return agent.state