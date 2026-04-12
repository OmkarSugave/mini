# create_user.py

from user_state import UserState


def create_user(
    programming,
    math,
    communication,
    business,
    ai_knowledge,
    discipline,
    consistency,
    risk_taking,
    focus,
    free_hours_per_day,
    hobby_type,
    stress_tolerance,

    # 🔥 NEW PARAMETERS
    age,
    career_choices,
    emotional_stability,
    decision_making
):
    """
    Factory function to create UserState
    """

    return UserState(
        programming=programming,
        math=math,
        communication=communication,
        business=business,
        ai_knowledge=ai_knowledge,
        discipline=discipline,
        consistency=consistency,
        risk_taking=risk_taking,
        focus=focus,
        free_hours_per_day=free_hours_per_day,
        hobby_type=hobby_type,
        stress_tolerance=stress_tolerance,

        # 🔥 NEW
        age=age,
        career_choices=career_choices,
        emotional_stability=emotional_stability,
        decision_making=decision_making
    )