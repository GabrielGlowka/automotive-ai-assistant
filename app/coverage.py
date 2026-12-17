def calculate_coverage(
    total: int,
    covered: int
) -> float:

    if total <= 0:
        raise ValueError(
            "Total must be greater than zero"
        )

    if covered < 0 or covered > total:
        raise ValueError(
            "Invalid covered requirements"
        )

    return round(covered / total * 100, 2)
