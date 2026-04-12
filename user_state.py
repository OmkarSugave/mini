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
        stress_tolerance=5,

        # 🔥 NEW FEATURES
        age=20,
        career_choices=None,
        emotional_stability=5,
        decision_making=5
    ):

        # ----------------------------
        # Core Skills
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

        # 🔥 NEW Behavioral
        self.emotional_stability = float(emotional_stability)
        self.decision_making = float(decision_making)

        # ----------------------------
        # Lifestyle
        # ----------------------------
        self.free_hours_per_day = float(free_hours_per_day)
        self.hobby_type = hobby_type

        # 🔥 NEW
        self.age = age
        self.career_choices = career_choices if career_choices else []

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

        # Apply system effects
        self.apply_hobby_effect()
        self.apply_age_effect()

        # Clamp values
        self._clamp_attributes()

    # -----------------------------------
    # AGE EFFECT (CORE UPGRADE)
    # -----------------------------------
    def apply_age_effect(self):

        if self.age < 20:
            self.risk_taking += 1
            self.stress_tolerance -= 1

        elif 20 <= self.age <= 30:
            self.focus += 1
            self.discipline += 1

        elif 30 < self.age <= 40:
            self.stress_tolerance += 1
            self.risk_taking -= 1

        else:
            self.stress_tolerance += 2
            self.risk_taking -= 2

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
    # Stress Adjustment
    # -----------------------------------
    def adjust_stress(self, amount):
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
            "emotional_stability",
            "decision_making",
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
            self.emotional_stability,
            self.decision_making,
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