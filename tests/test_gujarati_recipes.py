import pytest
from backend.app import create_app
from backend.ai_diet_engine import AIDietEngine

@pytest.fixture
def client(tmp_path):
    db_path = tmp_path / "test_gujarati.db"
    app = create_app({"TESTING": True, "DATABASE": str(db_path), "SECRET_KEY": "test-secret"})
    return app.test_client()

def test_gujarati_recipes_catalog_completeness():
    engine = AIDietEngine()
    recipes = engine.get_all_recipes_summary()
    keys = {r["dish_key"] for r in recipes}

    expected_gujarati_keys = {
        # Farsan & Breakfast
        "khaman_dhokla", "khatta_dhokla", "khandvi", "handvo", "muthiya",
        "patra", "surti_locho", "dhebra", "fafda", "gathiya", "bhakri",
        "thepla", "poha", "khichu", "methi_gota", "dal_vada",
        # Thali, Dal & Khichdi
        "gujarati_dal", "vaghareli_khichdi", "dal_dhokli", "rotlo_olo",
        "jowar_bhakri", "fada_khichdi", "khichdi", "kadhi",
        # Shaak / Sabzi
        "undhiyu", "sev_tameta", "bhindi_shaak", "dudhi_chana_dal",
        "lasaniya_batata", "rasawala_batata", "kaju_gathiya", "turiya_patra",
        "mag_nu_shaak", "ringan_batata", "karela_shaak", "kobi_shaak",
        # Street Food & Snacks
        "dabeli", "lilva_kachori", "panki", "chorafali",
        # Sweets & Drinks/Sides
        "sukhdi", "shrikhand", "dudhi_halwa", "lapsi", "mohanthal",
        "doodhpak", "chaas", "sambharo", "aamras"
    }
    assert expected_gujarati_keys.issubset(keys)
    guj_count = sum(1 for r in recipes if "gujarati" in r["category"])
    assert guj_count >= 35

def test_api_recipes_list_and_scaling(client):
    res = client.get("/api/meals/recipes")
    assert res.status_code == 200
    data = res.get_json()
    assert data["total"] >= 45
    assert any(r["dish_key"] == "undhiyu" for r in data["recipes"])

    # Fetch recipe with default servings (2) and scaled servings (4)
    res_2 = client.get("/api/meals/recipe?dish=khaman_dhokla")
    assert res_2.status_code == 200
    rec_2 = res_2.get_json()["recipe"]
    assert rec_2["servings"] == 2
    assert "Khaman Dhokla" in rec_2["name"]

    res_4 = client.get("/api/meals/recipe?dish=khaman_dhokla&servings=4")
    assert res_4.status_code == 200
    rec_4 = res_4.get_json()["recipe"]
    assert rec_4["servings"] == 4
    assert any("2 cup" in ing for ing in rec_4["ingredients"])

def test_ai_chat_recognizes_gujarati_dishes():
    engine = AIDietEngine()
    profile = {"age": 30, "gender": "female", "height_cm": 162, "weight_kg": 65, "cuisine": "gujarati"}
    for prompt, expected_name in [
        ("How to make authentic undhiyu?", "Undhiyu"),
        ("Make me khaman dhokla", "Khaman Dhokla"),
        ("Give me dal dhokli recipe", "Dal Dhokli"),
        ("Make me khichu", "Khichu")
    ]:
        res = engine.process_chat_message(prompt, [], profile)
        assert res["intent"] == "RECIPE_REQUEST"
        assert expected_name in res["reply"]
