import os
from openai import OpenAI
from dotenv import load_dotenv

# Load variables from the .env file
load_dotenv()

# Connect to Groq using the OpenAI-compatible API
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)


def plan_trip(origin, destination, days, budget):

    prompt = f"""
    You are a professional travel planner.

    Create a travel plan with these details:

    Origin: {origin}
    Destination: {destination}
    Number of days: {days}
    Total budget: {budget} EUR

    Give a practical and realistic travel plan.

    Include:
    - transportation suggestion
    - accommodation suggestion
    - daily activity ideas
    - estimated budget breakdown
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