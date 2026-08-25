import pytest
import tempfile
import os
from backend.app import create_app

@pytest.fixture
def client():
    db_fd, db_path = tempfile.mkstemp()
    app = create_app({
        "TESTING": True,
        "DATABASE": db_path,
        "SECRET_KEY": "test-key"
    })

    with app.test_client() as client:
        yield client

    os.close(db_fd)
    os.unlink(db_path)

def test_auth_workflow(client):
    # Signup
    res = client.post("/api/auth/signup", json={
        "name": "Sarah Connor",
        "email": "sarah@example.com",
        "password": "password123",
        "gender": "female"
    })
    assert res.status_code == 201
    assert res.json["user"]["name"] == "Sarah Connor"

    # Current user
    me_res = client.get("/api/auth/me")
    assert me_res.status_code == 200
    assert me_res.json["user"]["email"] == "sarah@example.com"

    # Logout
    logout_res = client.post("/api/auth/logout")
    assert logout_res.status_code == 200

    # Unauthenticated me
    unauth_res = client.get("/api/auth/me")
    assert unauth_res.status_code == 401

    # Login
    login_res = client.post("/api/auth/login", json={
        "email": "sarah@example.com",
        "password": "password123"
    })
    assert login_res.status_code == 200

def test_health_assessment_and_ai_chat(client):
    # Register & Login
    client.post("/api/auth/signup", json={
        "name": "David Miller",
        "email": "david@example.com",
        "password": "password123",
        "gender": "male"
    })

    # Submit Phase 1-4 Baseline Assessment
    assess_res = client.post("/api/health/assessment", json={
        "age": 30,
        "gender": "male",
        "height_cm": 178,
        "weight_kg": 76,
        "activity_level": "moderate",
        "sleep_hours": 7.5,
        "exercise_minutes": 45,
        "goal": "weight-loss",
        "condition": "diabetes"
    })
    assert assess_res.status_code == 200
    assert assess_res.json["bmi"] == 23.99
    assert assess_res.json["lifestyle_score"] > 70

    # Check Latest Assessment
    latest_res = client.get("/api/health/latest")
    assert latest_res.status_code == 200
    assert latest_res.json["assessment"]["weight_kg"] == 76

    # Chat with AI Nutritionist
    chat_res = client.post("/api/ai/chat", json={
        "message": "Give me a high protein diabetic diet plan"
    })
    assert chat_res.status_code == 200
    assert "reply" in chat_res.json

    # Submit Weekly Check-in
    checkin_res = client.post("/api/evolution/checkin", json={
        "weight_kg": 74.5,
        "sleep_hours": 8.0,
        "exercise_minutes": 50,
        "activity_level": "active",
        "energy_level": 9,
        "symptoms": "Feeling great, steady blood sugar",
        "notes": "Followed diet plan closely"
    })
    assert checkin_res.status_code == 201
    assert checkin_res.json["evolution"]["delta_weight_base"] == -1.5  # Down 1.5kg

    # Check History Log
    history_res = client.get("/api/health/history")
    assert history_res.status_code == 200
    assert len(history_res.json["history"]) == 2  # Baseline + Weekly
