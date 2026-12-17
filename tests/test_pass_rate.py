import pytest

from app.pass_rate import calculate_pass_rate

@pytest.mark.parametrize(
    "passed, failed, pass_rate",
    [
        (165, 94, 63.71),
        (100, 100, 50.0),
        (100, 0, 100.0),
        (100, 50, 66.67),
    ]
)
def test_valid_pass_rate(
    passed, failed, pass_rate
):
    assert calculate_pass_rate(
        passed, failed
    ) == pass_rate

@pytest.mark.parametrize(
    "passed, failed",
    [
        (0, 0),
        (-1, 0),
        (100, -1),  
    ]
)
def test_invalid_pass_rate(passed, failed):

    with pytest.raises(ValueError):
        calculate_pass_rate(passed, failed)
