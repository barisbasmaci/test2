from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_ai_insight(data):
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a senior business analyst"
            },
            {
                "role": "user",
                "content": f"Analyze this dataset: {data}"
            }
        ]
    )

    return response.choices[0].message.content