# report_generator.py

from analytics import success_score, stability_index


def generate_report(agents):

    print("\n" + "=" * 70)
    print("AI PARALLEL SELF — FINAL COMPARATIVE REPORT")
    print("=" * 70)

    for agent in agents:
        state = agent.state

        print(f"\nAgent: {agent.name}")
        print("-" * 50)

        print(f"Money: ₹{round(state.money, 2)}")
        print(f"AI Knowledge: {round(state.ai_knowledge, 2)}")
        print(f"Math Skill: {round(state.math, 2)}")
        print(f"Projects Completed: {state.projects_completed}")
        print(f"Network Connections: {state.network_connections}")
        print(f"Reputation: {state.reputation}")
        print(f"Career Level: {state.career_level}")
        print(f"Job Offers: {state.job_offers}")
        print(f"Final Stress: {round(state.stress, 2)}")
        print(f"Final Energy: {round(state.energy, 2)}")
        print(f"Burnout: {state.burnout}")

        print(f"Success Score: {round(success_score(state), 2)}")
        print(f"Stability Index: {round(stability_index(state), 2)}")

    print("\n" + "=" * 70)
    print("CATEGORY LEADERS")
    print("=" * 70)

    print("Highest Money:",
          max(agents, key=lambda a: a.state.money).name)

    print("Highest AI Knowledge:",
          max(agents, key=lambda a: a.state.ai_knowledge).name)

    print("Most Networked:",
          max(agents, key=lambda a: a.state.network_connections).name)

    print("Most Projects:",
          max(agents, key=lambda a: a.state.projects_completed).name)

    print("Most Stable:",
          max(agents, key=lambda a: stability_index(a.state)).name)

    print("Highest Success Score:",
          max(agents, key=lambda a: success_score(a.state)).name)

    print("=" * 70)