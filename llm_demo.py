import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
  
client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1",
    timeout=30.0,
    max_retries=0
)

response = client.responses.create(
    model="openai/gpt-oss-20b",
    instructions="You are an Automotive AI Assistant",
    input="Explain the difference between CAN and LIN communication",
    max_output_tokens=2000,    
)

print(response.output_text)