from dotenv import dotenv_values
from openai import OpenAI
import pandas as pd

# Load API key
config = dotenv_values(".env")
client = OpenAI(api_key=config["OPENAI_API_KEY"])

def get_ai_response(prompt, model="gpt-4"):
    # Send a prompt to OpenAI and return the AI-generated response.
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=150
    )
    return response.choices[0].message.content
