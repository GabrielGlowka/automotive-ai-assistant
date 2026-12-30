import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(override=True)
  
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

MODEL = os.getenv("GROQ_MODEL")

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {
            "role": "user",
            "content": "What is Automotive SPICE?"
        }
    ]
)

print(response.choices[0].message.content)

# response = client.responses.create(
#     model="openai/gpt-oss-20b",
#     instructions="You are an Automotive AI Assistant",
#     input="Explain the difference between CAN and LIN communication",
#     max_output_tokens=2000,    
# )

# print(response.output_text)