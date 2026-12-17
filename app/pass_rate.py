def calculate_pass_rate(
    passed: int,
    failed: int
) -> float:

    if passed < 0 or failed < 0:
        raise ValueError(
            "Must be zero or greater"
        )

    if passed + failed <= 0:
        raise ValueError(
            "Must be greater than zero"
        )

    if passed > (passed + failed) and failed > (passed + failed):
        raise ValueError(
            "Invalid"
        )

    return round(passed / (passed + failed) * 100, 2)
