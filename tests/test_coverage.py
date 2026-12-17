import pytest

from app.coverage import calculate_coverage

@pytest.mark.parametrize(
    "total, covered, expected",
    [
        (165, 94, 56.97),
        (100, 100, 100.0),
        (100, 0, 0.0),
        (100, 50, 50.0),
    ]
)
def test_valid_coverage(
    total, covered, expected
):
    assert calculate_coverage(
        total, covered
    ) == expected

@pytest.mark.parametrize(
    "total, covered",
    [
        (0, 0),
        (-1, 0),
        (100, -1),
        (100, 101),
    ]
)
def test_invalid_coverage(total, covered):

    with pytest.raises(ValueError):
        calculate_coverage(total, covered)
