import pytest
from backend.ai_diet_engine import AIDietEngine

def test_exact_macro_calculations():
    engine = AIDietEngine()
    stats = {
        "age": 28,
        "gender": "male",
        "height_cm": 175,
        "weight_kg": 75,
        "activity_level": "moderate",
        "exercise_minutes": 45,
        "goal": "weight-loss",
        "condition": "none"
    }

    targets = engine.calculate_exact_nutrition_targets(stats)
    assert targets["bmr"] > 1600
    assert targets["tdee"] > 2200
    assert targets["daily_calories"] < targets["tdee"]  # deficit for weight loss
    assert targets["protein_g"] >= round(75 * 1.6)      # high protein preserved
    assert targets["water_liters"] >= 2.5               # proper hydration
    assert targets["water_glasses"] >= 10

def test_diet_plan_structure():
    engine = AIDietEngine()
    stats = {
        "age": 32,
        "gender": "female",
        "height_cm": 162,
        "weight_kg": 65,
        "activity_level": "moderate",
        "exercise_minutes": 30,
        "goal": "manage-condition",
        "condition": "pcos",
        "dietary_preferences": ["Vegetarian"]
    }

    plan = engine.generate_clinical_diet_plan(stats)
    assert "targets" in plan
    assert "meals" in plan
    assert len(plan["meals"]) >= 5
    assert "clinical_guidelines" in plan
    assert "superfoods" in plan["clinical_guidelines"]
    assert "foods_to_avoid" in plan["clinical_guidelines"]

def test_ai_chat_response():
    engine = AIDietEngine()
    profile = {
        "age": 29,
        "gender": "male",
        "height_cm": 180,
        "weight_kg": 80,
        "activity_level": "moderate",
        "condition": "hypertension",
        "goal": "general-health"
    }

    # Ask for BP advice
    res = engine.process_chat_message("What should I eat for high blood pressure?", [], profile)
    assert "reply" in res
    assert "hypertension" in res["reply"].lower() or "blood pressure" in res["reply"].lower()

    # Ask to generate diet plan
    plan_res = engine.process_chat_message("Please generate my full diet plan", [], profile)
    assert plan_res["has_plan"] is True
    assert plan_res["diet_plan"] is not None
