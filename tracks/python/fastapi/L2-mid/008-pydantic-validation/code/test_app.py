import pytest
from fastapi.testclient import TestClient

from app import app
from demo import GOOD

client = TestClient(app)


def test_response_hides_internal_fields():
    response = client.post("/bookings", json=GOOD)
    assert response.status_code == 201
    assert response.json() == {"id": 1, "customer": "Lê Lan", "total": "90.50"}


@pytest.mark.parametrize(("change", "where"), [
    ({"customer": "   "}, ["body", "customer"]),
    ({"items": []}, ["body", "items"]),
    ({"address": {"street": "x"}}, ["body", "address", "city"]),
    ({"end": "2026-02-01"}, ["body"]),
    ({"is_admin": True}, ["body", "is_admin"]),
])
def test_bad_input_points_at_the_field(change, where):
    response = client.post("/bookings", json=GOOD | change)
    assert response.status_code == 422
    assert [problem["loc"] for problem in response.json()["detail"]] == [where]
