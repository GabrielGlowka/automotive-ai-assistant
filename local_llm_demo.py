import requests

URL = "http://localhost:11434/api/chat"

payload = {
    "model": "qwen2.5:3b",
    "messages": [
        {
            "role": "system",
            "content": (
                "You are an Automotive "
                "Software Engineer."
            )
        },
        {
            "role": "user",
            "content": "Explain UDS service 0x22."
        }
    ],
    "stream": False
}

response = requests.post(
    URL,
    json=payload,
    timeout=120
)

response.raise_for_status()

result = response.json()

print(result["message"]["content"])
