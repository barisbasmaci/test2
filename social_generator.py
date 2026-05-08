from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_social_posts(insights):
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a social media strategist"
            },
            {
                "role": "user",
                "content": f"Generate social media posts for: {insights}"
            }
        ]
    )

    return response.choices[0].message.content