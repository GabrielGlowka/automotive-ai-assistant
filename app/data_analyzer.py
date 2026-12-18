import pandas as pd

def analyze_coverage(
    requirements: pd.DataFrame,
    test_cases: pd.DataFrame
) -> dict:

    keys = ["Req_ID", "Variant"]

    # Validate requirement identifiers
    if requirements[keys].isna().any().any():
        raise ValueError("Missing requirement key")

    if requirements.duplicated(keys).any():
        raise ValueError("Duplicate requirement key")

    # Select valid test links
    links = (
        test_cases
        .dropna(subset=keys + ["Test_ID"])
        [keys]
        .drop_duplicates()
    )

    # Merge requirements with test links
    merged = requirements.merge(
        links,
        on=keys,
        how="left",
        indicator=True,
        validate="one_to_one"
    )

    # Identify uncovered requirements
    uncovered = merged[
        merged["_merge"] == "left_only"
    ]

    total = len(requirements)
    covered = total - len(uncovered)

    coverage = (
        round(covered / total * 100, 2)
        if total > 0 else None
    )

    return {
        "total": total,
        "covered": covered,
        "not_covered": len(uncovered),
        "coverage": coverage,
        "missing_requirements": (
            uncovered[keys]
            .to_dict(orient="records")
        )
    }