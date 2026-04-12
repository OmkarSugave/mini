from agent_profile import AgentProfile
from behavior_mapper import map_user_to_priorities
import copy


def create_parallel_agents(user):
    """
    Creates personalized agents based on:
    1. User behavior (existing logic)
    2. User-defined career choices (NEW)
    """

    agents = []

    # -----------------------------------
    # Behavioral Weight Mapping (existing logic)
    # -----------------------------------
    scores = map_user_to_priorities(user)
    total = sum(scores.values())

    if total == 0:
        total = 1

    research_weight = scores["Researcher"] / total
    founder_weight = scores["Founder"] / total
    academic_weight = scores["Academic"] / total

    # -----------------------------------
    # Create Agents from User Career Input (NEW CORE FEATURE)
    # -----------------------------------
    for career in user.career_choices:

        career_lower = career.lower()

        # Default priorities
        study = 0.4
        network = 0.3
        money = 0.3

        # Intelligent mapping
        if "data" in career_lower or "ai" in career_lower:
            study = research_weight
            network = 0.2
            money = 0.2

        elif "startup" in career_lower or "business" in career_lower:
            study = 0.2
            network = founder_weight
            money = founder_weight

        elif "government" in career_lower:
            study = 0.7
            network = 0.1
            money = 0.2

        elif "research" in career_lower or "phd" in career_lower:
            study = research_weight
            network = 0.2
            money = 0.1

        elif "teaching" in career_lower or "academic" in career_lower:
            study = academic_weight
            network = 0.1
            money = 0.1

        # Create agent
        agent = AgentProfile(
            name=career,
            priorities={
                "study": study,
                "network": network,
                "money": money
            }
        )

        agent.attach_state(copy.deepcopy(user))
        agents.append(agent)

    # -----------------------------------
    # Fallback (if no career entered)
    # -----------------------------------
    if not agents:

        researcher = AgentProfile(
            name="Researcher",
            priorities={"study": research_weight, "network": 0.2, "money": 0.1}
        )

        founder = AgentProfile(
            name="Founder",
            priorities={"study": 0.2, "network": founder_weight, "money": founder_weight}
        )

        academic = AgentProfile(
            name="Academic",
            priorities={"study": academic_weight, "network": 0.1, "money": 0.1}
        )

        researcher.attach_state(copy.deepcopy(user))
        founder.attach_state(copy.deepcopy(user))
        academic.attach_state(copy.deepcopy(user))

        agents = [researcher, founder, academic]

    return agents