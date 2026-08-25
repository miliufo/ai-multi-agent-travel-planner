import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)


def replan_trip(
    origin,
    destination,
    days,
    budget,
    travel_plan,
    budget_review
):

    prompt = f"""
    You are a travel replanning specialist.

    The original travel plan was judged NOT FEASIBLE.

    Origin: {origin}
    Destination: {destination}
    Number of days: {days}
    Budget: {budget} EUR

    Original plan:
    {travel_plan}

    Budget review:
    {budget_review}

    Create a revised travel plan that tries to fit the budget as closely as possible.

    Rules:
    1. Reduce unnecessary costs.
    2. Prefer free activities.
    3. Prefer low-cost transport and accommodation.
    4. Do not invent exact real-time prices.
    5. If the budget is still impossible, say so clearly.
    6. Produce a practical revised plan.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content