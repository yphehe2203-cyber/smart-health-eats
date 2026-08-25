import pytest
from backend.evolution_engine import process_weekly_checkin

def test_weekly_checkin_delta_loss():
    baseline = {
        "weight_kg": 75.0,
        "bmi": 24.49,
        "lifestyle_score": 70,
        "sleep_hours": 7.0,
        "exercise_minutes": 30
    }

    current = {
        "weight_kg": 73.2,
        "height_cm": 175.0,
        "sleep_hours": 8.0,
        "exercise_minutes": 45,
        "activity_level": "moderate",
        "energy_level": 8,
        "symptoms": "Feeling energetic, less bloating",
        "notes": "Followed diet plan consistently",
        "goal": "weight-loss"
    }

    result = process_weekly_checkin(current, previous_record=baseline, baseline_record=baseline)
    assert result["delta_weight_base"] == -1.8  # Lost 1.8 kg
    assert result["delta_score_base"] > 0       # Lifestyle improved
    assert "evolution_summary" in result
    assert len(result["evolution_summary"]) >= 2
    assert "calibration_advice" in result

def test_weekly_checkin_muscle_gain():
    baseline = {
        "weight_kg": 68.0,
        "bmi": 21.0,
        "lifestyle_score": 75,
        "sleep_hours": 7.5,
        "exercise_minutes": 45
    }

    current = {
        "weight_kg": 69.5,
        "height_cm": 180.0,
        "sleep_hours": 8.0,
        "exercise_minutes": 60,
        "activity_level": "active",
        "energy_level": 9,
        "symptoms": "",
        "notes": "Hit all daily protein targets",
        "goal": "muscle-gain"
    }

    result = process_weekly_checkin(current, previous_record=baseline, baseline_record=baseline)
    assert result["delta_weight_base"] == 1.5
    assert len(result["calibration_advice"]) >= 1
