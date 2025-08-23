from dotenv import dotenv_values
from openai import OpenAI
import pandas as pd

config = dotenv_values(".env")
client = OpenAI(api_key=config["OPENAI_API_KEY"])

# Make a completion request
response = client.completions.create(
    model="gpt-3.5-turbo-instruct",
    prompt="Say hello!",
    max_tokens=10
)

print(response.choices[0].text.strip())