import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
        api_key=os.environ["GROQ_API_KEY"],
        base_url="https://api.groq.com/openai/v1",
        timeout=30.0,
        max_retries=0
)
history = []

instructions = """You are an Automotive AI Assistant. Explain technical topics clearly. Do not invent technical parameters."""

while True:

    prompt = input("You: ")

    if prompt.lower() == "exit":
        break

    if not prompt.strip():
        continue

    history.append({
        "role": "user",
        "content": prompt
    })

    response = client.responses.create(
        model="openai/gpt-oss-20b",
        instructions=instructions,
        input=history,
        max_output_tokens=2000,
        store=False
    )

    answer = response.output_text

    history.append({
        "role": "assistant",
        "content": answer
    })

    print("AI:", answer)

    if response.usage:
        print(
            "Tokens:",
            response.usage.total_tokens
        )
