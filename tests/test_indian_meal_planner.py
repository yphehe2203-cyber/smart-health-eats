"""
Unit & Integration Tests for Culturally-Grounded Indian & Gujarati Meal Planner:
Tests 12 distinct Indian nutritional scenarios, regional cuisine flexibility,
multi-day meal variety, recipe generation, and ingredient substitutions.
"""
import pytest
from backend.ai_diet_engine import AIDietEngine
from backend.app import create_app
import json

@pytest.fixture
def client(tmp_path):
    db_file = tmp_path / "test_indian_meals.db"
    app = create_app({
        "TESTING": True,
        "DATABASE": str(db_file),
        "SECRET_KEY": "test-key"
    })
    with app.test_client() as client:
        yield client

def test_scenario_1_indian_vegetarian_default():
    """1. Indian vegetarian user gets familiar Indian foods by default, not exotic Western bowls."""
    engine = AIDietEngine()
    stats = {
        "age": 27,
        "gender": "female",
        "height_cm": 160,
        "weight_kg": 58,
        "activity_level": "moderate",
        "cuisine": "indian",
        "dietary_preferences": ["Vegetarian"],
        "goal": "general-health"
    }
    plan = engine.generate_clinical_diet_plan(stats, day_number=1)
    meal_names = " ".join([m["name"] for m in plan["meals"]]).lower()
    
    # Assert familiar Indian staples are present
    assert any(w in meal_names for w in ["poha", "roti", "dal", "khichdi", "chana", "thepla"])
    # Assert exotic ingredients are NOT forced by default
    assert "quinoa" not in meal_names
    assert "avocado" not in meal_names
    assert "kale" not in meal_names

def test_scenario_2_gujarati_vegetarian():
    """2. Gujarati vegetarian user receives traditional, authentic Gujarati meals."""
    engine = AIDietEngine()
    stats = {
        "age": 35,
        "gender": "male",
        "height_cm": 172,
        "weight_kg": 72,
        "activity_level": "moderate",
        "cuisine": "gujarati",
        "dietary_preferences": ["Vegetarian"],
        "goal": "weight-loss"
    }
    plan = engine.generate_clinical_diet_plan(stats, day_number=1)
    meal_text = json.dumps(plan["meals"]).lower()
    
    assert "tuvar dal" in meal_text or "gujarati" in meal_text or "rotli" in meal_text or "poha" in meal_text
    assert "khichdi" in meal_text
    assert "kadhi" in meal_text

def test_scenario_3_high_protein_vegetarian():
    """3. User requesting high-protein meals receives paneer, moong chilla, sprouts, dal, and chana."""
    engine = AIDietEngine()
    profile = {
        "age": 25,
        "gender": "male",
        "height_cm": 178,
        "weight_kg": 75,
        "activity_level": "active",
        "goal": "muscle-gain",
        "dietary_preferences": ["Vegetarian"]
    }
    res = engine.process_chat_message("How can I hit my high protein target on an Indian vegetarian diet?", [], profile)
    reply = res["reply"].lower()
    
    assert "paneer" in reply
    assert "chilla" in reply or "sprouts" in reply or "dal" in reply
    assert "roasted kala chana" in reply or "chana" in reply

def test_scenario_4_weight_management_indian():
    """4. User requesting weight-management meals gets proper calorie deficit with authentic Indian home food."""
    engine = AIDietEngine()
    stats = {
        "age": 30,
        "gender": "female",
        "height_cm": 165,
        "weight_kg": 70,
        "activity_level": "moderate",
        "goal": "weight-loss",
        "cuisine": "gujarati"
    }
    plan = engine.generate_clinical_diet_plan(stats, day_number=1)
    targets = plan["targets"]
    
    # Deficit verified
    assert targets["daily_calories"] < targets["tdee"]
    assert targets["protein_g"] >= round(70 * 1.6)
    
    # Everyday meals present
    meal_names = [m["name"] for m in plan["meals"]]
    assert any("Poha" in n or "Khichdi" in n or "Roti" in n for n in meal_names)

def test_scenario_5_simple_household_meals():
    """5. User requesting simple household meals receives dal, roti, sabzi, rice, and khichdi."""
    engine = AIDietEngine()
    profile = {"weight_kg": 68, "age": 30, "gender": "male", "height_cm": 170}
    res = engine.process_chat_message("Can I just eat simple normal household food like roti sabzi and dal chawal?", [], profile)
    reply = res["reply"].lower()
    
    assert "phulka" in reply or "roti" in reply
    assert "dal" in reply
    assert "rice" in reply or "bhat" in reply or "salad" in reply

def test_scenario_6_international_food_request():
    """6. User requesting international food gets flexible cuisine honoring their request."""
    engine = AIDietEngine()
    stats = {
        "age": 28,
        "gender": "female",
        "height_cm": 168,
        "weight_kg": 60,
        "activity_level": "moderate",
        "cuisine": "international",
        "dietary_preferences": ["International"]
    }
    cuisine = engine.detect_cuisine_preference(stats, custom_notes="I want mediterranean pasta salad")
    assert cuisine == "international"

def test_scenario_7_normal_indian_breakfast():
    """7. User asking for normal Indian breakfast gets poha, thepla, idli, upma, and chilla."""
    engine = AIDietEngine()
    profile = {"weight_kg": 65, "age": 28, "gender": "female", "height_cm": 162}
    res = engine.process_chat_message("Give me normal Indian breakfast options", [], profile)
    reply = res["reply"].lower()
    
    assert "poha" in reply
    assert "thepla" in reply or "chilla" in reply
    assert "idli" in reply or "upma" in reply

def test_scenario_8_gujarati_lunch():
    """8. User asking for Gujarati lunch gets balanced roti, dal, shaak, rice, kachumber, and chaas."""
    engine = AIDietEngine()
    profile = {"weight_kg": 70, "age": 32, "gender": "male", "height_cm": 175}
    res = engine.process_chat_message("What should I have for a healthy Gujarati lunch?", [], profile)
    reply = res["reply"].lower()
    
    assert "phulka" in reply or "rotli" in reply
    assert "dal" in reply
    assert "shaak" in reply or "sabzi" in reply
    assert "chaas" in reply

def test_scenario_9_light_indian_dinner():
    """9. User asking for light dinner gets moong dal khichdi, kadhi, or vegetable pulao."""
    engine = AIDietEngine()
    profile = {"weight_kg": 68, "age": 29, "gender": "female", "height_cm": 164}
    res = engine.process_chat_message("What are light dinner options?", [], profile)
    reply = res["reply"].lower()
    
    assert "khichdi" in reply
    assert "kadhi" in reply or "pulao" in reply or "dalia" in reply

def test_scenario_10_healthy_indian_snacks():
    """10. User asking for healthy snacks gets roasted makhana, roasted chana, chaas, and sprouts."""
    engine = AIDietEngine()
    profile = {"weight_kg": 72, "age": 30, "gender": "male", "height_cm": 174}
    res = engine.process_chat_message("What can I eat for healthy evening snacks?", [], profile)
    reply = res["reply"].lower()
    
    assert "makhana" in reply
    assert "chana" in reply
    assert "sprouts" in reply or "chaas" in reply

def test_scenario_11_and_12_ingredient_substitutions():
    """11 & 12. User asking to replace unavailable/exotic ingredients receives realistic Indian swaps."""
    engine = AIDietEngine()
    profile = {"weight_kg": 70, "age": 28, "gender": "male", "height_cm": 172}
    
    res = engine.process_chat_message("I don't have broccoli and avocado, what can I substitute?", [], profile)
    reply = res["reply"].lower()
    
    assert "lauki" in reply or "cauliflower" in reply or "bhindi" in reply or "green peas" in reply
    assert "peanuts" in reply or "ghee" in reply or "oil" in reply

def test_multi_day_meal_variety():
    """Verify that Meal Planner creates rotating variety across days 1 through 7."""
    engine = AIDietEngine()
    stats = {"weight_kg": 70, "age": 28, "gender": "male", "height_cm": 175, "cuisine": "gujarati"}
    
    day1_plan = engine.generate_clinical_diet_plan(stats, day_number=1)
    day2_plan = engine.generate_clinical_diet_plan(stats, day_number=2)
    day3_plan = engine.generate_clinical_diet_plan(stats, day_number=3)
    day4_plan = engine.generate_clinical_diet_plan(stats, day_number=4)
    
    # Breakfasts should vary
    assert day1_plan["meals"][0]["name"] != day2_plan["meals"][0]["name"]
    assert day2_plan["meals"][0]["name"] != day3_plan["meals"][0]["name"]
    assert day3_plan["meals"][0]["name"] != day4_plan["meals"][0]["name"]

def test_recipe_generation():
    """Verify built-in recipe generator provides authentic steps for common Indian dishes."""
    engine = AIDietEngine()
    
    khichdi_rec = engine.get_recipe_for_dish("khichdi")
    assert "Moong Dal" in khichdi_rec["name"]
    assert len(khichdi_rec["ingredients"]) >= 5
    assert len(khichdi_rec["steps"]) >= 4
    
    thepla_rec = engine.get_recipe_for_dish("thepla")
    assert "Thepla" in thepla_rec["name"]
    assert any("methi" in i.lower() for i in thepla_rec["ingredients"])

def test_api_week_plan_and_recipe_endpoints(client):
    """Integration test for /api/meals/week-plan and /api/meals/recipe."""
    # 1. Week plan endpoint
    res = client.get("/api/meals/week-plan?cuisine=gujarati")
    assert res.status_code == 200
    data = res.get_json()
    assert "week_plan" in data
    assert len(data["week_plan"]) == 7
    assert data["week_plan"][0]["day_name"] == "Monday"
    assert len(data["week_plan"][0]["meals"]) == 6

    # 2. Recipe endpoint
    res_rec = client.get("/api/meals/recipe?dish=thepla")
    assert res_rec.status_code == 200
    rec_data = res_rec.get_json()
    assert "recipe" in rec_data
    assert "Thepla" in rec_data["recipe"]["name"]
