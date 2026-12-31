import os
import json
from dotenv import load_dotenv
from ollama import Client
from app.schemas import TestCaseSpecification

load_dotenv()

def generate_local_test_case(
    requirement_id: str,
    requirement: str,
    client=None
) -> TestCaseSpecification:

    if not requirement.strip():
        raise ValueError("Empty requirement")

    if client is None:
        client = Client(
            host=os.getenv(
                "OLLAMA_HOST",
                "http://localhost:11434"
            ),
            timeout=120.0
        )

    schema = (
        TestCaseSpecification.model_json_schema()
    )

    response = client.chat(
        model=os.getenv(
            "OLLAMA_MODEL",
            "qwen2.5:3b"
        ),
        messages=[
            {
                "role": "system",
                "content": (
                    "Act as an Automotive "
                    "Software Test Engineer. "
                    "Generate a draft test case. "
                    "Do not invent missing parameters. "
                    "Number steps consecutively from 1."
                )
            },
            {
                "role": "user",
                "content": json.dumps({
                    "requirement_id": requirement_id,
                    "requirement": requirement
                })
            }
        ],
        format=schema,
        options={
            "temperature": 0.1,
            "num_ctx": 4096
        },
        stream=False
    )

    result = (
        TestCaseSpecification.model_validate_json(
            response.message.content
        )
    )

    if result.requirement_id != requirement_id:
        raise ValueError(
            "Requirement ID mismatch"
        )

    return result
