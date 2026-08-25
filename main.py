from app.graph.travel_graph import travel_graph


def main():
    initial_state = {
        "origin": "Vienna",
        "destination": "Barcelona",
        "days": 3,
        "budget": 100,
        "travel_plan": "",
        "budget_review": "",
        "budget_status": "",
        "revised_plan": "",
        "final_itinerary": "",
        "replan_count": 0,
        "max_replans": 2,
    }

    print("🌍 AI TRAVEL AGENT")
    print("=================")
    print(
        f'{initial_state["origin"]} → '
        f'{initial_state["destination"]} | '
        f'{initial_state["days"]} days | '
        f'Budget: €{initial_state["budget"]}'
    )
    print()

    # Run the LangGraph workflow
    result = travel_graph.invoke(initial_state)

    print("🧭 PLANNER AGENT")
    print("----------------")
    print(result["travel_plan"])

    print()
    print("💰 BUDGET AGENT")
    print("----------------")
    print(result["budget_review"])

    if result["revised_plan"]:
        print()
        print("🔄 REPLANNER AGENT")
        print("------------------")
        print(result["revised_plan"])

    print()
    print("📅 FINAL ITINERARY")
    print("------------------")
    print(result["final_itinerary"])


if __name__ == "__main__":
    main()