import numpy as np

def calculate_metrics(actual, predicted):

    actual = np.asarray(
        actual, dtype=np.float64
    )

    predicted = np.asarray(
        predicted, dtype=np.float64
    )

    if actual.shape != predicted.shape:
        raise ValueError("Shape mismatch")

    if actual.size == 0:
        raise ValueError("Empty dataset")

    if not (
        np.isfinite(actual).all()
        and np.isfinite(predicted).all()
    ):
        raise ValueError("Invalid values")

    errors = actual - predicted

    mse = np.mean(errors ** 2)
    mae = np.mean(np.abs(errors))

    return {
        "mse": float(mse),
        "mae": float(mae),
        "rmse": float(np.sqrt(mse))
    }
