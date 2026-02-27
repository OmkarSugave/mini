from agent_profile import AgentProfile
from behavior_mapper import map_user_to_priorities
import copy


def create_parallel_agents(user):
    """
    Factory function.
    Creates three personalized parallel selves based on user psychology.
    """

    scores = map_user_to_priorities(user)
    total = sum(scores.values())

    # Prevent division by zero
    if total == 0:
        total = 1

    research_weight = scores["Researcher"] / total
    founder_weight = scores["Founder"] / total
    academic_weight = scores["Academic"] / total

    researcher = AgentProfile(
        name="Researcher",
        priorities={
            "study": research_weight,
            "network": 0.2,
            "money": 0.1
        }
    )

    founder = AgentProfile(
        name="Founder",
        priorities={
            "study": 0.2,
            "network": founder_weight,
            "money": founder_weight
        }
    )

    academic = AgentProfile(
        name="Academic",
        priorities={
            "study": academic_weight,
            "network": 0.1,
            "money": 0.1
        }
    )

    # Attach independent state copies
    researcher.attach_state(copy.deepcopy(user))
    founder.attach_state(copy.deepcopy(user))
    academic.attach_state(copy.deepcopy(user))

    return [researcher, founder, academic]