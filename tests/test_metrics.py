import pytest

from app.metrics import calculate_metrics


def test_perfect_prediction():

    result = calculate_metrics(
        [10, 20, 30],
        [10, 20, 30]
    )

    assert result["mse"] == 0
    assert result["mae"] == 0
    assert result["rmse"] == 0


def test_prediction_error():

    result = calculate_metrics(
        [10, 20, 30],
        [11, 22, 25]
    )

    assert result["mse"] == 10
    assert result["mae"] == pytest.approx(8 / 3)
    assert result["rmse"] == pytest.approx(10 ** 0.5)


@pytest.mark.parametrize(
    "actual, predicted",
    [
        ([], []),
        ([1, 2], [1]),
        ([float("nan")], [1]),
        ([1], [float("inf")])
    ]
)
def test_invalid_input(actual, predicted):

    with pytest.raises(ValueError):
        calculate_metrics(actual, predicted)
