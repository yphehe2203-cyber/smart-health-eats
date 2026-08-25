import pytest
from backend.health_engine import (
    calculate_bmi,
    get_bmi_category,
    get_ideal_weight_range,
    calculate_lifestyle_score,
    get_lifestyle_category,
    process_health_assessment
)

def test_bmi_calculation():
    # 70 kg, 175 cm => BMI = 70 / (1.75^2) = 22.86
    bmi = calculate_bmi(70, 175)
    assert bmi == 22.86
    assert get_bmi_category(bmi) == "Healthy Weight"

def test_bmi_categories():
    assert get_bmi_category(17.5) == "Underweight"
    assert get_bmi_category(22.0) == "Healthy Weight"
    assert get_bmi_category(27.5) == "Overweight"
    assert get_bmi_category(32.0) == "Obesity Class I"
    assert get_bmi_category(36.0) == "Obesity Class II+"

def test_invalid_bmi_inputs():
    with pytest.raises(ValueError):
        calculate_bmi(-50, 170)
    with pytest.raises(ValueError):
        calculate_bmi(70, 0)

def test_lifestyle_score():
    # Optimal sleep (8h), 45 min exercise, active level
    score_high = calculate_lifestyle_score(8.0, 50, "active")
    assert score_high == 100
    assert get_lifestyle_category(score_high) == "Optimal Vitality"

    # Moderate sleep (6.5h), 20 min exercise, sedentary level
    score_med = calculate_lifestyle_score(6.5, 20, "sedentary")
    assert 50 <= score_med < 70
    assert get_lifestyle_category(score_med) == "Building Consistency"

def test_health_assessment_pipeline():
    result = process_health_assessment(
        age=30,
        gender="female",
        height_cm=165,
        weight_kg=60,
        activity_level="moderate",
        sleep_hours=8.0,
        exercise_minutes=45,
        condition="diabetes",
        goals="weight-loss"
    )
    assert "bmi" in result
    assert result["bmi_category"] == "Healthy Weight"
    assert "lifestyle_score" in result
    assert "condition_guidance" in result
    assert "Diabetes" in result["condition_guidance"]["name"]
