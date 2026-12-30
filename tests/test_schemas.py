import pytest
from pydantic import ValidationError
from app.schemas import (
    TestStep,
    TestCaseSpecification
)

def valid_data():

    return {
        "requirement_id": "REQ001",
        "objective": "Verify overcurrent",
        "technique": "Boundary Value Analysis",
        "preconditions": [],
        "steps": [
            {
                "step": 1,
                "action": "Set current",
                "expected": "Check fault"
            }
        ],
        "assumptions": [],
        "open_questions": []
    }


def test_valid_schema():

    result = TestCaseSpecification.model_validate(
        valid_data()
    )

    assert result.requirement_id == "REQ001"
    assert len(result.steps) == 1


@pytest.mark.parametrize(
    "number",
    [0, -1, "1", True]
)
def test_invalid_step(number):

    with pytest.raises(ValidationError):

        TestStep(
            step=number,
            action="Set current",
            expected="Check fault"
        )

def test_invalid_technique():

    data = valid_data()
    data["technique"] = "UNKNOWN"

    with pytest.raises(ValidationError):
        TestCaseSpecification.model_validate(data)


def test_empty_steps():

    data = valid_data()
    data["steps"] = []

    with pytest.raises(ValidationError):
        TestCaseSpecification.model_validate(data)


def test_invalid_numbering():

    data = valid_data()
    data["steps"][0]["step"] = 2

    with pytest.raises(ValidationError):
        TestCaseSpecification.model_validate(data)


def test_extra_field():

    data = valid_data()
    data["status"] = "APPROVED"

    with pytest.raises(ValidationError):
        TestCaseSpecification.model_validate(data)
