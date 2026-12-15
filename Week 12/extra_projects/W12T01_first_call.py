import os

from openai import OpenAI

api_key = os.environ.get("AI_API_KEY")
if not api_key:
    raise SystemExit("AI_API_KEY not set.")

client = OpenAI(api_key=api_key)

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "In one sentence, what is SQL injection?"},
    ],
)

print(response.choices[0].message.content)
print("Total tokens used:", response.usage.total_tokens)
