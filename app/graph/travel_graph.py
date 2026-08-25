from langgraph.graph import StateGraph, START, END
from app.agents.replanner_agent import replan_trip
from app.graph.state import TravelState
from app.agents.planner_agent import plan_trip
from app.agents.budget_agent import review_budget
from app.agents.itinerary_agent import create_itinerary


def planner_node(state: TravelState):
    travel_plan = plan_trip(
        origin=state["origin"],
        destination=state["destination"],
        days=state["days"],
        budget=state["budget"],
    )

    return {
        "travel_plan": travel_plan
    }
def replanner_node(state: TravelState):

    current_plan = state["revised_plan"] or state["travel_plan"]

    revised_plan = replan_trip(
        origin=state["origin"],
        destination=state["destination"],
        days=state["days"],
        budget=state["budget"],
        travel_plan=current_plan,
        budget_review=state["budget_review"],
    )

    return {
        "revised_plan": revised_plan,
        "replan_count": state["replan_count"] + 1,
    }

def budget_node(state: TravelState):

    plan_to_review = state["revised_plan"] or state["travel_plan"]

    budget_result = review_budget(
        travel_plan=plan_to_review,
        budget=state["budget"],
    )

    return {
        "budget_review": budget_result["review"],
        "budget_status": budget_result["status"],
    }
def route_budget(state: TravelState):

    status = state["budget_status"]
    replan_count = state["replan_count"]
    max_replans = state["max_replans"]

    print()
    print(
        f"🔀 SUPERVISOR DECISION: {status} "
        f"| Replans: {replan_count}/{max_replans}"
    )
    print()

    if status in ["FEASIBLE", "TIGHT"]:
        return "itinerary"

    if (
        status == "NOT_FEASIBLE"
        and replan_count < max_replans
    ):
        return "replanner"

    return "itinerary"

def itinerary_node(state: TravelState):

    selected_plan = state["revised_plan"] or state["travel_plan"]

    final_itinerary = create_itinerary(
        origin=state["origin"],
        destination=state["destination"],
        days=state["days"],
        budget=state["budget"],
        travel_plan=selected_plan,
        budget_review=state["budget_review"],
    )

    return {
        "final_itinerary": final_itinerary
    }


builder = StateGraph(TravelState)

builder.add_node("planner", planner_node)
builder.add_node("budget", budget_node)
builder.add_node("replanner", replanner_node)
builder.add_node("itinerary", itinerary_node)

builder.add_edge(START, "planner")
builder.add_edge("planner", "budget")

builder.add_conditional_edges(
    "budget",
    route_budget,
    {
        "itinerary": "itinerary",
        "replanner": "replanner",
    }
)

builder.add_edge("replanner", "budget")
builder.add_edge("itinerary", END)

travel_graph = builder.compile()