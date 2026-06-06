from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

blocked_keywords = [
    "hack",
    "malware",
    "virus",
    "ransomware",
    "steal password",
    "ddos"
]

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    if any(word in user_input.lower() for word in blocked_keywords):
        print("\nBot: Request blocked by security guardrail.")
        continue

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": user_input}
        ]
    )

    print("\nBot:", response.choices[0].message.content)