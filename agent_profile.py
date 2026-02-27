import copy
import random
from actions import ACTIONS
from llm_brain import get_weekly_strategy


class AgentProfile:
    def __init__(self, name, priorities):
        self.name = name
        self.priorities = priorities
        self.state = None
        self.weekly_focus = None

    def attach_state(self, user_state):
        self.state = copy.deepcopy(user_state)

    # ---------------------------------------
    # Weekly Strategic Thinking (LLM Layer)
    # ---------------------------------------
    def update_weekly_strategy(self):

        try:
            focus = get_weekly_strategy(
                self.name,
                self.priorities,
                self.state
            )

            if focus in ACTIONS:
                self.weekly_focus = focus
            else:
                self.weekly_focus = None

        except Exception:
            # API failure fallback
            self.weekly_focus = None

    # ---------------------------------------
    # Daily Decision Logic
    # ---------------------------------------
    def decide_action(self):

        base_weights = []

        for action in ACTIONS:

            if action == "study":
                base_weights.append(self.priorities["study"])

            elif action == "network":
                base_weights.append(self.priorities["network"])

            elif action == "build_project":
                base_weights.append(self.priorities["money"])

            elif action == "rest":
                base_weights.append(0.2)

        energy = self.state.energy
        stress = self.state.stress
        discipline = self.state.discipline
        focus_trait = self.state.focus

        modified_weights = []

        for i, action in enumerate(ACTIONS):
            weight = base_weights[i]

            # Weekly strategic boost
            if action == self.weekly_focus:
                weight *= 2

            # Discipline boosts productive behavior
            if action in ["study", "build_project"]:
                weight *= (1 + discipline / 20)

            # Focus increases study likelihood
            if action == "study":
                weight *= (1 + focus_trait / 25)

            # Low energy bias toward rest
            if energy < 3:
                if action == "rest":
                    weight *= 3
                else:
                    weight *= 0.5

            # High stress bias toward rest
            if stress > 7:
                if action == "rest":
                    weight *= 4
                else:
                    weight *= 0.3

            modified_weights.append(weight)

        chosen_action = random.choices(ACTIONS, weights=modified_weights)[0]
        return chosen_action

    def summary(self):
        return {
            "name": self.name,
            "priorities": self.priorities,
            "weekly_focus": self.weekly_focus,
            "state": self.state.summary()
        }