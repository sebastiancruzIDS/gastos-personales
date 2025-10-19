import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import json
from gastos_app import create_app
from config import TestConfig

def test_crud_flow():
    app = create_app(test_config=TestConfig().__dict__)
    client = app.test_client()

    # Empty list
    r = client.get("/api/gastos")
    assert r.status_code == 200
    assert r.get_json() == []

    # Create
    r = client.post("/api/gastos", json={"descripcion": "Café", "monto": 50})
    assert r.status_code == 201
    gid = r.get_json()["id"]

    # Total
    r = client.get("/api/total")
    assert r.status_code == 200
    assert r.get_json()["total"] == 50.0

    # Delete
    r = client.delete(f"/api/gastos/{gid}")
    assert r.status_code == 200

    # Back to zero
    r = client.get("/api/total")
    assert r.get_json()["total"] == 0.0
