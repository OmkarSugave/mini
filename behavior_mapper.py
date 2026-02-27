def map_user_to_priorities(user):
    """
    Maps psychological profile to career inclination scores.
    Produces relative inclination values.
    """

    # Research inclination
    research_score = (
        user.ai_knowledge * 0.4 +
        user.focus * 0.3 +
        user.discipline * 0.3
    )

    # Founder inclination
    founder_score = (
        user.business * 0.4 +
        user.risk_taking * 0.3 +
        user.communication * 0.3
    )

    # Academic inclination
    academic_score = (
        user.math * 0.4 +
        user.discipline * 0.3 +
        user.consistency * 0.3
    )

    # Prevent all-zero case
    if research_score == 0 and founder_score == 0 and academic_score == 0:
        research_score = founder_score = academic_score = 1

    return {
        "Researcher": research_score,
        "Founder": founder_score,
        "Academic": academic_score
    }