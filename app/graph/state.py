from typing import TypedDict


class TravelState(TypedDict):
    origin: str
    destination: str
    days: int
    budget: float

    travel_plan: str
    budget_review: str
    budget_status: str

    revised_plan: str

    replan_count: int
    max_replans: int

    final_itinerary: str