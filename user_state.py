class UserState:
    def __init__(
        self,
        programming=4,
        math=3,
        communication=5,
        business=2,
        ai_knowledge=3,
        discipline=5,
        consistency=5,
        risk_taking=5,
        focus=5,
        free_hours_per_day=4,
        hobby_type="Technical",
        stress_tolerance=5
    ):

        # ----------------------------
        # Core Skills (0–10)
        # ----------------------------
        self.programming = float(programming)
        self.math = float(math)
        self.communication = float(communication)
        self.business = float(business)
        self.ai_knowledge = float(ai_knowledge)

        # ----------------------------
        # Behavioral Traits
        # ----------------------------
        self.discipline = float(discipline)
        self.consistency = float(consistency)
        self.risk_taking = float(risk_taking)
        self.focus = float(focus)
        self.stress_tolerance = float(stress_tolerance)

        # ----------------------------
        # Lifestyle
        # ----------------------------
        self.free_hours_per_day = float(free_hours_per_day)
        self.hobby_type = hobby_type

        # ----------------------------
        # Dynamic State
        # ----------------------------
        self.energy = 7.0
        self.stress = 2.0

        # ----------------------------
        # Career Metrics
        # ----------------------------
        self.money = 0.0
        self.projects_completed = 0
        self.network_connections = 1
        self.reputation = 0
        self.job_offers = 0

        # ----------------------------
        # Long-Term State
        # ----------------------------
        self.career_level = 0
        self.years_passed = 0
        self.burnout = False

        # Apply hobby adjustments
        self.apply_hobby_effect()

        # Clamp all values
        self._clamp_attributes()

    # -----------------------------------
    # Hobby Effects
    # -----------------------------------
    def apply_hobby_effect(self):

        if self.hobby_type == "Technical":
            self.programming += 0.5
            self.ai_knowledge += 0.5

        elif self.hobby_type == "Creative":
            self.communication += 0.5
            self.business += 0.3

        elif self.hobby_type == "Social":
            self.communication += 1
            self.network_connections += 2

        elif self.hobby_type == "Fitness":
            self.energy += 1
            self.adjust_stress(-0.5)

    # -----------------------------------
    # Stress Adjustment (Tolerance-Based)
    # -----------------------------------
    def adjust_stress(self, amount):
        """
        Stress change is moderated by stress tolerance.
        Higher tolerance reduces stress impact.
        """
        modifier = 1 - (self.stress_tolerance / 15)
        self.stress += amount * modifier
        self._clamp_attributes()

    # -----------------------------------
    # Clamp Variables
    # -----------------------------------
    def _clamp_attributes(self):

        bounded = [
            "programming", "math", "communication",
            "business", "ai_knowledge",
            "discipline", "consistency",
            "risk_taking", "focus",
            "stress_tolerance",
            "energy", "stress"
        ]

        for attr in bounded:
            value = getattr(self, attr)
            setattr(self, attr, max(0, min(value, 10)))

    # -----------------------------------
    # Vector Representation
    # -----------------------------------
    def to_vector(self):
        return [
            self.programming,
            self.math,
            self.communication,
            self.business,
            self.ai_knowledge,
            self.discipline,
            self.consistency,
            self.risk_taking,
            self.focus,
            self.energy,
            self.stress,
            self.money,
            self.projects_completed,
            self.network_connections,
            self.reputation,
            self.career_level
        ]

    # -----------------------------------
    # Summary
    # -----------------------------------
    def summary(self):
        return vars(self)