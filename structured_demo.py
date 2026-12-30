from app.llm_client import (
    generate_structured_test_case
)

def main():

    result = generate_structured_test_case(
        requirement_id="REQ001",
        requirement=(
            "The software shall detect "
            "overcurrent when the measured "
            "current exceeds 5 A."
        )
    )

    print(result.model_dump_json(indent=4))

    for step in result.steps:

        print(f"Step: {step.step}")
        print(f"Action: {step.action}")
        print(f"Expected: {step.expected}")


if __name__ == "__main__":
    main()
