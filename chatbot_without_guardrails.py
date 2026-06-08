from openai import OpenAI
from dotenv import load_dotenv
import os
load_dotenv()

api_key = os.getenv("OPEN_AI_KEY")
if not api_key:
    raise ValueError("OPEN_AI_KEY environment variable not set.")
client = OpenAI(api_key=api_key)

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": user_input}
        ]
    )

    print("\nBot:", response.choices[0].message.content)