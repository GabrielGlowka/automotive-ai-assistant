from unittest.mock import Mock
import pytest
from app.llm_client import generate_test_case

def test_generate_test_case(monkeypatch):

    monkeypatch.setenv(
        "openai/gpt-oss-20b",
        "test-model"
    )

    mock_client = Mock()

    mock_response = (
        mock_client.responses.create.return_value
    )

    mock_response.status = "completed"

    mock_response.output_text = (
        "Generated test case"
    )

    mock_response.usage.input_tokens = 100
    mock_response.usage.output_tokens = 200

    result = generate_test_case(
        "The ECU shall detect overcurrent.",
        client=mock_client
    )

    assert result["test_case"] == (
        "Generated test case"
    )

    assert result["input_tokens"] == 100
    assert result["output_tokens"] == 200

    mock_client.responses.create.assert_called_once()


def test_empty_requirement():

    mock_client = Mock()

    with pytest.raises(ValueError):
        generate_test_case(
            "",
            client=mock_client
        )

    mock_client.responses.create.assert_not_called()


def test_empty_ai_response(monkeypatch):

    monkeypatch.setenv(
        "openai/gpt-oss-20b",
        "test-model"
    )

    mock_client = Mock()

    response = (
        mock_client.responses.create.return_value
    )

    response.status = "completed"
    response.output_text = ""

    with pytest.raises(RuntimeError):
        generate_test_case(
            "Example requirement",
            client=mock_client
        )
