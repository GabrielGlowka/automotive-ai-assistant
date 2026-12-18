import pandas as pd
import pytest

from app.data_analyzer import analyze_coverage

def test_partial_coverage():

    requirements = pd.DataFrame({
        "Req_ID": ["R01", "R02"],
        "Variant": ["B4", "B4"]
    })

    tests = pd.DataFrame({
        "Req_ID": ["R01"],
        "Variant": ["B4"],
        "Test_ID": ["TC01"]
    })

    result = analyze_coverage(
        requirements, tests
    )

    assert result["total"] == 2
    assert result["covered"] == 1
    assert result["coverage"] == 50.0


def test_duplicate_links():

    requirements = pd.DataFrame({
        "Req_ID": ["R01"],
        "Variant": ["B4"]
    })

    tests = pd.DataFrame({
        "Req_ID": ["R01", "R01"],
        "Variant": ["B4", "B4"],
        "Test_ID": ["TC01", "TC02"]
    })

    result = analyze_coverage(
        requirements, tests
    )

    assert result["covered"] == 1
    assert result["coverage"] == 100.0


def test_wrong_variant():

    requirements = pd.DataFrame({
        "Req_ID": ["R01"],
        "Variant": ["B4"]
    })

    tests = pd.DataFrame({
        "Req_ID": ["R01"],
        "Variant": ["B2"],
        "Test_ID": ["TC01"]
    })

    result = analyze_coverage(
        requirements, tests
    )

    assert result["coverage"] == 0.0


def test_duplicate_requirements():

    requirements = pd.DataFrame({
        "Req_ID": ["R01", "R01"],
        "Variant": ["B4", "B4"]
    })

    tests = pd.DataFrame(
        columns=["Req_ID", "Variant", "Test_ID"]
    )

    with pytest.raises(ValueError):
        analyze_coverage(requirements, tests)
