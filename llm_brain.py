# llm_brain.py

import os


def get_weekly_strategy(agent_name, priorities, state):
    """
    Returns weekly focus using OpenAI if available.
    Fails safely if OpenAI not installed or API key missing.
    """

    try:
        from openai import OpenAI
    except ImportError:
        return None  # OpenAI not installed → silently disable

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None  # No API key → disable

    client = OpenAI(api_key=api_key)

    prompt = f"""
You are simulating a student named {agent_name}.

AI Knowledge: {state.ai_knowledge}
Projects: {state.projects_completed}
Network: {state.network_connections}
Energy: {state.energy}
Stress: {state.stress}
Money: {state.money}

Choose ONE focus for next 7 days:
study
build_project
network
rest

Respond with one word only.
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
        )

        answer = response.choices[0].message.content.strip().lower()

        if answer in ["study", "build_project", "network", "rest"]:
            return answer

        return None

    except Exception:
        return None