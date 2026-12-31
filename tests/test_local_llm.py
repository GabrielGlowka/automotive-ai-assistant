import json
from unittest.mock import Mock
import pytest
from app.local_llm import generate_local_test_case

def valid_response():

    return {
        "requirement_id": "REQ001",
        "objective": "Verify overcurrent",
        "technique": "Boundary Value Analysis",
        "preconditions": [],
        "steps": [
            {
                "step": 1,
                "action": "Set current to 5 A",
                "expected": "No overcurrent"
            }
        ],
        "assumptions": [],
        "open_questions": []
    }

def test_valid_local_response():

    client = Mock()

    client.chat.return_value.message.content = (
        json.dumps(valid_response())
    )

    result = generate_local_test_case(
        "REQ001",
        "Example requirement",
        client=client
    )

    assert result.requirement_id == "REQ001"
    assert len(result.steps) == 1

    client.chat.assert_called_once()

def test_empty_requirement():

    client = Mock()

    with pytest.raises(ValueError):

        generate_local_test_case(
            "REQ001",
            "",
            client=client
        )

    client.chat.assert_not_called()

def test_wrong_requirement_id():

    client = Mock()

    data = valid_response()
    data["requirement_id"] = "REQ999"

    client.chat.return_value.message.content = (
        json.dumps(data)
    )

    with pytest.raises(ValueError):

        generate_local_test_case(
            "REQ001",
            "Example requirement",
            client=client
        )
