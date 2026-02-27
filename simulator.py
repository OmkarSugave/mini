from world_rules import apply_action, check_milestones, yearly_evaluation
from environment import Environment


def run_simulation(agent, years=3, verbose=False, use_llm=False):
    """
    Multi-year life simulation engine.

    Parameters:
        agent     : AgentProfile instance
        years     : number of simulated years
        verbose   : print logs if True
        use_llm   : enable weekly AI strategic thinking
    """

    env = Environment()
    current_env = "Stable"

    total_days = years * 365

    for day in range(1, total_days + 1):

        # ---------------------------------------
        # Weekly Strategic Thinking (Optional)
        # ---------------------------------------
        if use_llm and day % 7 == 1:
            agent.update_weekly_strategy()

        # ---------------------------------------
        # Daily Decision
        # ---------------------------------------
        action = agent.decide_action()

        # ---------------------------------------
        # Apply Daily Effects
        # ---------------------------------------
        agent.state = apply_action(agent.state, action)

        # ---------------------------------------
        # Check Milestones (Environment Aware)
        # ---------------------------------------
        agent.state = check_milestones(agent.state, current_env)

        # Optional logging
        if verbose and day % 30 == 0:
            print(
                f"Day {day} | {agent.name} | "
                f"Action: {action} | "
                f"Money: {round(agent.state.money, 2)} | "
                f"Stress: {round(agent.state.stress, 2)}"
            )

        # ---------------------------------------
        # Yearly Updates
        # ---------------------------------------
        if day % 365 == 0:

            # Update macro environment
            current_env = env.update_year()

            # Structured yearly evaluation
            agent.state = yearly_evaluation(agent.state)

            # Apply macroeconomic shock
            if current_env == "Recession":
                agent.state.money *= 0.8
                agent.state.adjust_stress(1)

            elif current_env == "AI_Boom":
                agent.state.money += 500000
                agent.state.ai_knowledge += 0.5

            elif current_env == "Funding_Winter":
                agent.state.money *= 0.9
                agent.state.adjust_stress(0.5)

            if verbose:
                print("\n----------------------------------")
                print(f"Year {agent.state.years_passed} Completed")
                print(f"Environment: {current_env}")
                print(f"Career Level: {agent.state.career_level}")
                print(f"Money: {round(agent.state.money, 2)}")
                print("----------------------------------\n")

        # ---------------------------------------
        # Burnout Check
        # ---------------------------------------
        if agent.state.burnout:
            if verbose:
                print(
                    f"{agent.name} burned out in year "
                    f"{agent.state.years_passed}"
                )
            break

    return agent.state