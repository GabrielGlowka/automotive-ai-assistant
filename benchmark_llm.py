import time
from ollama import chat

start = time.perf_counter()

response = chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": (
                "Explain CAN bus communication."
            )
        }
    ],
    stream=False
)

elapsed = time.perf_counter() - start

tokens = response.eval_count or 0
duration_ns = response.eval_duration or 0

duration_s = duration_ns / 1_000_000_000

tokens_per_second = (
    tokens / duration_s
    if duration_s > 0 else 0
)

print(response.message.content)
print(f"Latency: {elapsed:.2f} s")
print(f"Output tokens: {tokens}")
print(f"Generation time: {duration_s:.2f} s")
print(f"Speed: {tokens_per_second:.2f} tok/s")