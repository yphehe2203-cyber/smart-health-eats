import pytest
from backend.ai_diet_engine import AIDietEngine

@pytest.fixture
def engine():
    return AIDietEngine()

@pytest.fixture
def sample_user():
    return {
        "id": 1,
        "age": 28,
        "gender": "male",
        "height": 175,
        "weight": 70,
        "activity": "moderate",
        "health_goals": "weight-loss",
        "disease_condition": "none",
        "cuisine": "gujarati"
    }

def test_casual_recipe_request_khichdi(engine, sample_user):
    """Scenario 1: 'Make me khichdi' -> yields structured recipe with ingredients & instructions."""
    res = engine.process_chat_message("Make me khichdi", [], sample_user)
    assert res["intent"] == "RECIPE_REQUEST"
    assert "Khichdi" in res["reply"]
    assert "Ingredients:" in res["reply"]
    assert "Cooking Instructions:" in res["reply"]
    assert "Approximate Nutrition" in res["reply"]
    assert "Smart Health & Eats Tip:" in res["reply"]

def test_conversational_recipe_request(engine, sample_user):
    """Scenario 2: 'How do I make khichdi?' -> directly yields recipe."""
    res = engine.process_chat_message("How do I make khichdi?", [], sample_user)
    assert res["intent"] == "RECIPE_REQUEST"
    assert "Khichdi" in res["reply"]
    assert "1." in res["reply"]

def test_healthy_variation(engine, sample_user):
    """Scenario 3: 'Give me a healthy khichdi'."""
    res = engine.process_chat_message("Give me a healthy khichdi", [], sample_user)
    assert res["intent"] in ["RECIPE_REQUEST", "RECIPE_MODIFICATION"]
    assert "Khichdi" in res["reply"]

def test_followup_modification_high_protein(engine, sample_user):
    """Scenario 4: Multi-turn 'Make it high protein' remembers active dish."""
    history = [
        {"role": "user", "text": "Make me khichdi"},
        {"role": "assistant", "text": "Here is your Moong Dal Khichdi recipe..."}
    ]
    res = engine.process_chat_message("Make it high protein", history, sample_user)
    assert res["intent"] == "RECIPE_MODIFICATION"
    assert "High-Protein" in res["reply"] or "paneer" in res["reply"].lower() or "protein" in res["reply"].lower()

def test_missing_ingredient_ghee_substitution(engine, sample_user):
    """Scenario 5: 'I don't have ghee' -> suggests healthy accessible oils."""
    history = [
        {"role": "user", "text": "Make me khichdi"},
        {"role": "assistant", "text": "Here is your Moong Dal Khichdi recipe..."}
    ]
    res = engine.process_chat_message("I don't have ghee", history, sample_user)
    assert res["intent"] == "DIETARY_SUBSTITUTION"
    assert "oil" in res["reply"].lower() or "groundnut" in res["reply"].lower() or "mustard" in res["reply"].lower()

def test_servings_scaling_for_4_people(engine, sample_user):
    """Scenario 6: 'Make it for 4 people' scales quantities."""
    history = [
        {"role": "user", "text": "Make me thepla"},
        {"role": "assistant", "text": "Here is your Methi Thepla recipe..."}
    ]
    res = engine.process_chat_message("Make it for 4 people", history, sample_user)
    assert res["intent"] == "RECIPE_MODIFICATION"
    assert "Servings:** 4 people" in res["reply"]
    # 1 cup base wheat flour scaled for 4 people (factor 2.0) -> 2 cup
    assert "2 cup whole wheat flour" in res["reply"] or "2.0 cup whole wheat flour" in res["reply"]

def test_nutrition_inquiry(engine, sample_user):
    """Scenario 7: 'How many calories does it have?'."""
    history = [
        {"role": "user", "text": "Make me khichdi"},
        {"role": "assistant", "text": "Here is your Moong Dal Khichdi recipe..."}
    ]
    res = engine.process_chat_message("How many calories does it have?", history, sample_user)
    assert res["intent"] == "NUTRITION_INFORMATION"
    assert "Calories:" in res["reply"]
    assert "Protein:" in res["reply"]

def test_ingredient_based_cooking(engine, sample_user):
    """Scenario 8: 'I have rice and moong dal' -> suggests 3 wholesome dishes."""
    res = engine.process_chat_message("I have rice and moong dal", [], sample_user)
    assert res["intent"] == "INGREDIENT_BASED_MEAL"
    assert "1." in res["reply"]
    assert "2." in res["reply"]
    assert "3." in res["reply"]

def test_followup_selection_make_the_first_one(engine, sample_user):
    """Scenario 8b: Follow-up 'Make the first one' after ingredient suggestions."""
    history = [
        {"role": "user", "text": "I have rice and moong dal"},
        {"role": "assistant", "text": "With your available ingredients, here are 3 wholesome meals:\n1. **Nutritious Moong Dal Vegetable Khichdi**: ...\n2. **Comfort Yellow Moong Dal with Steamed Rice**: ...\n3. **High-Protein Paneer Vegetable Pulao**: ..."}
    ]
    res = engine.process_chat_message("Make the first one", history, sample_user)
    assert res["intent"] == "RECIPE_REQUEST"
    assert "Khichdi" in res["reply"]
    assert "Ingredients:" in res["reply"]
    assert "Cooking Instructions:" in res["reply"]

def test_meal_suggestion_dinner(engine, sample_user):
    """Scenario 9: 'What should I eat for dinner?'."""
    res = engine.process_chat_message("What should I eat for dinner?", [], sample_user)
    assert res["intent"] == "MEAL_SUGGESTION"
    assert "dinner" in res["reply"].lower() or "khichdi" in res["reply"].lower()

def test_high_protein_breakfast_target(engine, sample_user):
    """Scenario 10: 'Give me a high protein breakfast'."""
    res = engine.process_chat_message("Give me a high protein breakfast", [], sample_user)
    assert res["intent"] == "MEAL_SUGGESTION"
    assert "protein" in res["reply"].lower()
    assert "chilla" in res["reply"].lower() or "poha" in res["reply"].lower()

def test_subjective_light_meal(engine, sample_user):
    """Scenario 11: 'I want something light'."""
    res = engine.process_chat_message("I want something light", [], sample_user)
    assert res["intent"] == "MEAL_SUGGESTION"
    assert "light" in res["reply"].lower() or "gut-friendly" in res["reply"].lower()

def test_paneer_dinner_request(engine, sample_user):
    """Scenario 12: 'Give me something healthy with paneer'."""
    res = engine.process_chat_message("Give me something healthy with paneer", [], sample_user)
    assert res["intent"] == "MEAL_SUGGESTION"
    assert "paneer" in res["reply"].lower()

def test_onion_replacement_substitution(engine, sample_user):
    """Scenario 13: 'Can I replace onion?'."""
    history = [
        {"role": "user", "text": "Make me poha"},
        {"role": "assistant", "text": "Here is your Vegetable Poha recipe..."}
    ]
    res = engine.process_chat_message("Can I replace onion?", history, sample_user)
    assert res["intent"] == "DIETARY_SUBSTITUTION"
    assert "ginger" in res["reply"].lower() or "hing" in res["reply"].lower() or "without onions" in res["reply"].lower()

def test_vegetarian_modifier(engine, sample_user):
    """Scenario 14: 'Make this vegetarian'."""
    history = [
        {"role": "user", "text": "Make me pulao"},
        {"role": "assistant", "text": "Here is your Pulao recipe..."}
    ]
    res = engine.process_chat_message("Make this vegetarian", history, sample_user)
    assert res["intent"] == "RECIPE_MODIFICATION"
    assert "Pulao" in res["reply"]

def test_potatoes_and_rice_cooking(engine, sample_user):
    """Scenario 15: 'What can I make with potatoes and rice?'."""
    res = engine.process_chat_message("What can I make with potatoes and rice?", [], sample_user)
    assert res["intent"] == "INGREDIENT_BASED_MEAL"
    assert "Pulao" in res["reply"] or "Aloo" in res["reply"] or "Tehri" in res["reply"]
