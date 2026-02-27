# environment.py

import random


class Environment:
    """
    Represents macroeconomic environment.
    Updates once per year.
    """

    STATES = {
        "Recession": 0.20,
        "AI_Boom": 0.15,
        "Funding_Winter": 0.15,
        "Stable": 0.50
    }

    def __init__(self):
        self.state = "Stable"

    def update_year(self):
        """
        Randomly updates environment based on defined probabilities.
        """

        rand = random.random()
        cumulative = 0

        for state_name, probability in self.STATES.items():
            cumulative += probability
            if rand <= cumulative:
                self.state = state_name
                break

        return self.state