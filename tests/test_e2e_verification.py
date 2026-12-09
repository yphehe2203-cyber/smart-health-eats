import os
import tempfile
from backend.app import create_app
from backend.ai_diet_engine import AIDietEngine

def test_complete_e2e_workflow():
    db_fd, db_path = tempfile.mkstemp()
    try:
        app = create_app({'TESTING': True, 'DATABASE': db_path, 'SECRET_KEY': 'test-secret'})
        client = app.test_client()

        # 1. User Signup
        res = client.post('/api/auth/signup', json={
            'email': 'champion@wellplate.com',
            'password': 'Password123!',
            'name': 'Pooja Patel',
            'gender': 'female'
        })
        assert res.status_code == 201

        # 2. 4-Phase Health Baseline Assessment
        assess_payload = {
            'age': 30,
            'gender': 'female',
            'height_cm': 162.0,
            'weight_kg': 68.0,
            'activity_level': 'moderate',
            'sleep_hours': 7.5,
            'exercise_minutes': 35,
            'goal': 'weight-loss',
            'condition': 'diabetes,pcos',
            'cuisine': 'gujarati'
        }
        res = client.post('/api/health/assessment', json=assess_payload)
        assert res.status_code == 200
        assess_data = res.get_json()
        assert assess_data["bmi"] == 25.91
        assert assess_data["lifestyle_score"] > 75

        # Exact Macro Calculations
        targets = AIDietEngine().calculate_exact_nutrition_targets(assess_payload)
        assert targets["daily_calories"] > 1400
        assert targets["protein_g"] >= 100
        assert targets["water_liters"] >= 2.5

        # 3. AI Dietitian Natural Language Recipe Request
        res_chat = client.post('/api/ai/chat', json={'message': 'Make me khichdi', 'chat_history': []})
        assert res_chat.status_code == 200
        chat_res = res_chat.get_json()
        assert chat_res["intent"] == "RECIPE_REQUEST"
        assert "Khichdi" in chat_res["reply"]
        assert "WellPlate Health Tip:" in chat_res["reply"]

        # 4. AI Full-Day Personalized Diet Plan
        res_plan = client.post('/api/ai/generate-diet-plan', json={
            'cuisine': 'gujarati',
            'condition': 'diabetes',
            'dietary_preferences': ['vegetarian']
        })
        assert res_plan.status_code == 200
        plan_data = res_plan.get_json()['diet_plan']
        assert "Diabetes" in plan_data["title"]
        assert len(plan_data["meals"]) >= 5

        # 5. Weekly Body Check-In & Evolution Comparison
        checkin_payload = {
            'weight_kg': 66.5,
            'waist_cm': 78.0,
            'energy_level': 8,
            'sleep_hours': 8.0,
            'exercise_minutes': 45,
            'activity_level': 'active',
            'symptoms': 'Digestion improved, feeling energetic',
            'notes': 'Followed the Gujarati diet plan consistently'
        }
        res_checkin = client.post('/api/evolution/checkin', json=checkin_payload)
        assert res_checkin.status_code == 201
        evol_data = res_checkin.get_json()['evolution']
        assert evol_data["delta_weight_base"] == -1.5
        assert len(evol_data["evolution_summary"]) >= 1

        # 6. Historical Timeline Log
        res_hist = client.get('/api/health/history')
        assert res_hist.status_code == 200
        assert len(res_hist.get_json()["history"]) == 2

        # 7. 7-Day Meal Planner & Recipe Studio
        res_week = client.get('/api/meals/week-plan?cuisine=gujarati')
        assert res_week.status_code == 200
        assert len(res_week.get_json()["week_plan"]) == 7

        res_rec = client.get('/api/meals/recipe?dish=thepla')
        assert res_rec.status_code == 200
        assert "Thepla" in res_rec.get_json()["recipe"]["name"]

    finally:
        os.close(db_fd)
        if os.path.exists(db_path):
            os.unlink(db_path)
