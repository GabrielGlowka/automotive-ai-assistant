import pytest
from fastapi.testclient import TestClient
from app.api import app

client = TestClient(app)

def test_health():

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "OK"}

@pytest.mark.parametrize(
    "total, covered, expected",
    [
        (165, 94, 56.97),
        (100, 100, 100.0),
        (100, 0, 0.0)
    ]
)
def test_valid_coverage(total, covered, expected):

    response = client.post(
        "/coverage/calculate",
        json={
            "total": total,
            "covered": covered
        }
    )

    assert response.status_code == 200
    assert response.json()["coverage"] == expected

@pytest.mark.parametrize(
    "total, covered",
    [
        (0, 0),
        (100, 101),
        (100, -1)
    ]
)
def test_invalid_coverage(total, covered):

    response = client.post(
        "/coverage/calculate",
        json={
            "total": total,
            "covered": covered
        }
    )

    assert response.status_code == 400

def test_invalid_data_type():

    response = client.post(
        "/coverage/calculate",
        json={
            "total": 100,
            "covered": "abc"
        }
    )

    assert response.status_code == 422

def test_metrics():

    response = client.post(
        "/metrics",
        json={
            "actual": [10, 20, 30],
            "predicted": [11, 22, 25]
        }
    )

    assert response.status_code == 200
    assert response.json()["mse"] == 10

def test_unknown_endpoint():

    response = client.get("/unknown")

    assert response.status_code == 404
