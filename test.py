from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

res = client.responses.create(
    model="gpt-4.1-mini",
    input="Say hello"
)

print(res.output_text)