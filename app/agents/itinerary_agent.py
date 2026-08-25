import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)


def create_itinerary(
    origin,
    destination,
    days,
    budget,
    travel_plan,
    budget_review
):
    prompt = f"""
    You are a professional travel itinerary specialist.

    Origin: {origin}
    Destination: {destination}
    Number of days: {days}
    Total budget: {budget} EUR

    Initial travel plan:
    {travel_plan}

    Budget review:
    {budget_review}

    Your job:
    1. Create a realistic day-by-day itinerary.
    2. Follow the budget review.
    3. Prefer free or low-cost activities when the budget is tight.
    4. Include morning, afternoon, and evening.
    5. Do not claim real-time prices or availability.
    6. If the budget is unrealistic, clearly say so.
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