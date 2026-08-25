import os
import json

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)


def review_budget(travel_plan, budget):

    prompt = f"""
    You are a travel budget specialist.

    Review the travel plan below and check whether it is realistically possible
    within a total budget of {budget} EUR.

    Travel plan:
    {travel_plan}

    Return ONLY valid JSON in this exact structure:

    {{
      "status": "FEASIBLE" or "TIGHT" or "NOT_FEASIBLE",
      "review": "Your detailed budget review here"
    }}

    Rules:
    - Identify unrealistic or underestimated costs.
    - Estimate a realistic total cost.
    - If needed, suggest cheaper alternatives.
    - Do not invent exact real-time prices.
    - Clearly state when prices are estimates.
    - Do not include markdown.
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

    raw_output = response.choices[0].message.content

    result = json.loads(raw_output)

    return result