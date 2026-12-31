from app.local_llm import generate_local_test_case

def main():

    result = generate_local_test_case(
        requirement_id="REQ001",
        requirement=(
            "The software shall detect "
            "overcurrent when the measured "
            "current exceeds 5 A."
        )
    )

    print(result.model_dump_json(indent=4))


if __name__ == "__main__":
    main()
