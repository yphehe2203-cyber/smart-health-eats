import pytest
from backend.web_search_engine import WebSearchEngine
from backend.ai_diet_engine import AIDietEngine

@pytest.fixture
def web_engine():
    return WebSearchEngine()

@pytest.fixture
def ai_engine():
    return AIDietEngine()

@pytest.fixture
def test_profile():
    return {
        "id": 1,
        "name": "Pooja Patel",
        "age": 29,
        "gender": "female",
        "height_cm": 162,
        "weight_kg": 65,
        "activity_level": "moderate",
        "health_goals": "manage-condition",
        "disease_condition": "hypertension",
        "cuisine": "gujarati"
    }

def test_web_search_dash_diet(web_engine, test_profile):
    """Test web knowledge retrieval for DASH diet."""
    res = web_engine.research_and_answer("What is the DASH diet for blood pressure?", test_profile)
    assert res["intent"] == "WEB_SEARCH_KNOWLEDGE"
    assert "Live Web Search" in res["reply"]
    assert "DASH" in res["reply"]
    assert "WellPlate Health Tip:" in res["reply"]
    assert len(res["sources"]) >= 1

def test_web_search_shakshuka_recipe(web_engine, test_profile):
    """Test international recipe generation via web knowledge."""
    res = web_engine.research_and_answer("How to make Authentic Shakshuka?", test_profile)
    assert res["intent"] == "WEB_SEARCH_KNOWLEDGE"
    assert "Shakshuka" in res["reply"]
    assert "Ingredients:" in res["reply"]
    assert "Cooking Instructions:" in res["reply"]
    assert "Approximate Nutrition" in res["reply"]
    assert "WellPlate Health Tip:" in res["reply"]

def test_web_search_gout_uric_acid(web_engine, test_profile):
    """Test clinical knowledge for Gout and Uric Acid."""
    res = web_engine.research_and_answer("Can I eat tomatoes if I have high uric acid or gout?", test_profile)
    assert res["intent"] == "WEB_SEARCH_KNOWLEDGE"
    assert "Purine" in res["reply"] or "Gout" in res["reply"] or "Uric" in res["reply"]
    assert "WellPlate Health Tip:" in res["reply"]

def test_ai_diet_engine_routes_web_search_queries(ai_engine, test_profile):
    """Test that AIDietEngine automatically routes global diet and search queries."""
    res = ai_engine.process_chat_message("Search the web for Mediterranean diet benefits for heart health", [], test_profile)
    assert res["intent"] == "WEB_SEARCH_KNOWLEDGE"
    assert "Live Web Search" in res["reply"]
    assert "Mediterranean" in res["reply"]
    assert "WellPlate Health Tip:" in res["reply"]

def test_ai_diet_engine_routes_rare_foods(ai_engine, test_profile):
    """Test query on rare health items like Ashwagandha or Matcha."""
    res = ai_engine.process_chat_message("Tell me about Matcha green tea benefits and calories", [], test_profile)
    assert res["intent"] == "WEB_SEARCH_KNOWLEDGE"
    assert "Live Web Search" in res["reply"]
    assert "WellPlate Health Tip:" in res["reply"]

def test_ai_diet_engine_fallback_general_query(ai_engine, test_profile):
    """Test general knowledge questions not in local database."""
    res = ai_engine.process_chat_message("What are the health benefits of fermented kimchi for gut microbiome?", [], test_profile)
    assert res["intent"] == "WEB_SEARCH_KNOWLEDGE"
    assert "Live Web Search" in res["reply"]
    assert "WellPlate Health Tip:" in res["reply"]
