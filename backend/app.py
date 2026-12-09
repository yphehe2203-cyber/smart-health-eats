"""
WellPlate: Eat Smart. Live Well. — Main Flask Application & Comprehensive API Gateway
"""
import os
import json
from functools import wraps
from pathlib import Path
from flask import Flask, request, jsonify, session, render_template, g

from backend.database import get_db_connection, init_db
from backend.auth_service import register_user, authenticate_user, get_user_by_id
from backend.health_engine import process_health_assessment
from backend.ai_diet_engine import AIDietEngine
from backend.evolution_engine import process_weekly_checkin

PROJECT_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = PROJECT_ROOT / "templates"
STATIC_DIR = PROJECT_ROOT / "static"

def create_app(test_config=None):
    app = Flask(
        __name__,
        template_folder=str(TEMPLATES_DIR),
        static_folder=str(STATIC_DIR),
        static_url_path="/static"
    )

    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY", "smart-health-eats-secret-key-2026"),
        DATABASE=os.environ.get("SMART_HEALTH_DB", str(Path(__file__).resolve().parent / "smart_health_eats.db")),
        TESTING=False
    )

    if test_config:
        app.config.update(test_config)

    # Initialize DB
    with app.app_context():
        init_db(app.config["DATABASE"])

    ai_engine = AIDietEngine()

    def get_db():
        if "db" not in g:
            g.db = get_db_connection(app.config["DATABASE"])
        return g.db

    @app.teardown_appcontext
    def close_db(error=None):
        db = g.pop("db", None)
        if db is not None:
            db.close()

    def login_required(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if "user_id" not in session:
                return jsonify({"error": "Authentication required. Please sign in."}), 401
            return f(*args, **kwargs)
        return decorated_function

    def get_current_user():
        user_id = session.get("user_id")
        if not user_id:
            return None
        return get_user_by_id(user_id, app.config["DATABASE"])

    # ---------------------------------------------------------
    # Frontend Template Routes
    # ---------------------------------------------------------
    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/login")
    @app.route("/login.html")
    def login_page():
        return render_template("login.html")

    @app.route("/onboarding")
    @app.route("/onboarding.html")
    def onboarding_page():
        return render_template("onboarding.html")

    @app.route("/dashboard")
    @app.route("/dashboard.html")
    @app.route("/deshbord.html")
    def dashboard_page():
        return render_template("dashboard.html")

    @app.route("/ai-nutritionist")
    @app.route("/ai-nutritionist.html")
    def ai_nutritionist_page():
        return render_template("ai_nutritionist.html")

    @app.route("/weekly-checkin")
    @app.route("/weekly-checkin.html")
    def weekly_checkin_page():
        return render_template("weekly_checkin.html")

    @app.route("/health-history")
    @app.route("/health-history.html")
    def health_history_page():
        return render_template("health_history.html")

    @app.route("/meal-planner")
    @app.route("/meal-planner.html")
    def meal_planner_page():
        return render_template("meal_planner.html")

    @app.route("/recipe-studio")
    @app.route("/recipe-studio.html")
    @app.route("/recipe-geerator.html")
    def recipe_studio_page():
        return render_template("recipe_studio.html")

    @app.route("/grocery-list")
    @app.route("/grocery-list.html")
    def grocery_list_page():
        return render_template("grocery_list.html")

    @app.route("/weekly-summary")
    @app.route("/weekly-summary.html")
    def weekly_summary_page():
        return render_template("weekly_summary.html")

    @app.route("/profile")
    @app.route("/profile.html")
    def profile_page():
        return render_template("profile.html")

    # ---------------------------------------------------------
    # Authentication Endpoints
    # ---------------------------------------------------------
    @app.route("/api/auth/signup", methods=["POST"])
    def api_signup():
        data = request.get_json(silent=True) or {}
        name = data.get("name", "")
        email = data.get("email", "")
        password = data.get("password", "")
        gender = data.get("gender", "other")

        user, err = register_user(name, email, password, gender, app.config["DATABASE"])
        if err:
            return jsonify({"error": err}), 400

        session.clear()
        session["user_id"] = user["id"]
        return jsonify({"user": user, "message": "Account created successfully"}), 201

    @app.route("/api/auth/login", methods=["POST"])
    def api_login():
        data = request.get_json(silent=True) or {}
        email = data.get("email", "")
        password = data.get("password", "")

        user, err = authenticate_user(email, password, app.config["DATABASE"])
        if err:
            return jsonify({"error": err}), 401

        session.clear()
        session["user_id"] = user["id"]
        return jsonify({"user": user, "message": "Signed in successfully"}), 200

    @app.route("/api/auth/logout", methods=["POST"])
    def api_logout():
        session.clear()
        return jsonify({"message": "Signed out successfully"}), 200

    @app.route("/api/auth/me", methods=["GET"])
    def api_me():
        user = get_current_user()
        if not user:
            return jsonify({"user": None}), 401
        return jsonify({"user": user}), 200

    # ---------------------------------------------------------
    # Health Assessment & Baseline Endpoints
    # ---------------------------------------------------------
    @app.route("/api/health/assessment", methods=["POST"])
    def api_health_assessment():
        data = request.get_json(silent=True) or {}
        try:
            age = int(data.get("age", 25))
            gender = str(data.get("gender", "other"))
            height_cm = float(data.get("height_cm") or data.get("height", 170))
            weight_kg = float(data.get("weight_kg") or data.get("weight", 70))
            activity_level = str(data.get("activity_level") or data.get("activity", "moderate"))
            sleep_hours = float(data.get("sleep_hours", 7.5))
            exercise_minutes = int(data.get("exercise_minutes", 30))
            condition = str(data.get("condition") or data.get("disease_condition") or data.get("disease", "none"))
            goals = str(data.get("goal") or data.get("health_goals", "general-health"))
            dietary_preferences = data.get("dietary_preferences") or data.get("restrictions") or []
            if isinstance(dietary_preferences, list):
                prefs_str = json.dumps(dietary_preferences)
            else:
                prefs_str = str(dietary_preferences)

            # Process Assessment Calculations
            result = process_health_assessment(
                age, gender, height_cm, weight_kg,
                activity_level, sleep_hours, exercise_minutes,
                condition, goals
            )

            # Store in DB if user logged in
            user_id = session.get("user_id")
            record_id = None
            if user_id:
                db = get_db()
                cursor = db.cursor()

                # Check if this is the first baseline record or a checkin
                cursor.execute("SELECT COUNT(*) as count FROM health_records WHERE user_id = ?", (user_id,))
                count = cursor.fetchone()["count"]
                checkin_type = "baseline" if count == 0 else "manual"
                week_number = 1 if count == 0 else count + 1

                cursor.execute("""
                    INSERT INTO health_records (
                        user_id, checkin_type, week_number, age, gender, height_cm, weight_kg,
                        activity_level, sleep_hours, exercise_minutes, exercise_hours,
                        disease_condition, health_goals, dietary_preferences,
                        bmi, bmi_category, lifestyle_score, lifestyle_category
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    user_id, checkin_type, week_number, age, gender, height_cm, weight_kg,
                    activity_level, sleep_hours, exercise_minutes, result["exercise_hours"],
                    condition, goals, prefs_str,
                    result["bmi"], result["bmi_category"], result["lifestyle_score"], result["lifestyle_category"]
                ))
                db.commit()
                record_id = cursor.lastrowid

            result["record_id"] = record_id
            return jsonify(result), 200

        except ValueError as e:
            return jsonify({"error": f"Invalid input values: {str(e)}"}), 400
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    @app.route("/api/health/latest", methods=["GET"])
    @login_required
    def api_health_latest():
        user_id = session["user_id"]
        db = get_db()
        cursor = db.cursor()
        cursor.execute("""
            SELECT * FROM health_records
            WHERE user_id = ?
            ORDER BY created_at DESC, id DESC
            LIMIT 1
        """, (user_id,))
        row = cursor.fetchone()
        if not row:
            return jsonify({"assessment": None}), 200

        record = dict(row)
        if isinstance(record.get("dietary_preferences"), str):
            try:
                record["dietary_preferences"] = json.loads(record["dietary_preferences"])
            except Exception:
                pass
        return jsonify({"assessment": record}), 200

    @app.route("/api/health/history", methods=["GET"])
    @login_required
    def api_health_history():
        user_id = session["user_id"]
        db = get_db()
        cursor = db.cursor()
        cursor.execute("""
            SELECT * FROM health_records
            WHERE user_id = ?
            ORDER BY created_at DESC, id DESC
        """, (user_id,))
        rows = cursor.fetchall()
        history = [dict(r) for r in rows]
        return jsonify({"history": history}), 200

    @app.route("/api/health/baseline", methods=["GET"])
    @login_required
    def api_health_baseline():
        user_id = session["user_id"]
        db = get_db()
        cursor = db.cursor()
        cursor.execute("""
            SELECT * FROM health_records
            WHERE user_id = ?
            ORDER BY created_at ASC, id ASC
            LIMIT 1
        """, (user_id,))
        row = cursor.fetchone()
        return jsonify({"baseline": dict(row) if row else None}), 200

    # ---------------------------------------------------------
    # AI Nutritionist & Diet Plan Generator Endpoints
    # ---------------------------------------------------------
    @app.route("/api/ai/chat", methods=["POST"])
    @login_required
    def api_ai_chat():
        data = request.get_json(silent=True) or {}
        user_message = data.get("message", "").strip()
        if not user_message:
            return jsonify({"error": "Message cannot be empty."}), 400

        user_id = session["user_id"]
        db = get_db()
        cursor = db.cursor()

        # Get latest user health profile
        cursor.execute("""
            SELECT * FROM health_records WHERE user_id = ? ORDER BY created_at DESC, id DESC LIMIT 1
        """, (user_id,))
        latest_record = cursor.fetchone()

        user_profile = dict(latest_record) if latest_record else {
            "age": 28, "gender": "male", "height_cm": 175, "weight_kg": 70,
            "activity_level": "moderate", "sleep_hours": 7.5, "exercise_minutes": 30,
            "disease_condition": "General Health", "health_goals": "Healthy Living",
            "dietary_preferences": []
        }

        # Save user message to history
        cursor.execute("""
            INSERT INTO ai_chat_messages (user_id, role, content) VALUES (?, 'user', ?)
        """, (user_id, user_message))
        db.commit()

        # Retrieve recent history for context
        cursor.execute("""
            SELECT role, content FROM ai_chat_messages WHERE user_id = ? ORDER BY id DESC LIMIT 6
        """, (user_id,))
        history = [dict(r) for r in reversed(cursor.fetchall())]

        # Process with AI Diet Engine
        response_data = ai_engine.process_chat_message(user_message, history, user_profile)

        # Save assistant message to history
        meta = json.dumps({"has_plan": response_data["has_plan"]})
        cursor.execute("""
            INSERT INTO ai_chat_messages (user_id, role, content, meta_json) VALUES (?, 'assistant', ?, ?)
        """, (user_id, response_data["reply"], meta))
        db.commit()

        return jsonify(response_data), 200

    @app.route("/api/ai/generate-diet-plan", methods=["POST"])
    @login_required
    def api_generate_diet_plan():
        data = request.get_json(silent=True) or {}
        user_id = session["user_id"]
        db = get_db()
        cursor = db.cursor()

        # Fetch latest health record
        cursor.execute("""
            SELECT * FROM health_records WHERE user_id = ? ORDER BY created_at DESC, id DESC LIMIT 1
        """, (user_id,))
        latest_record = cursor.fetchone()

        profile = dict(latest_record) if latest_record else {}
        # Override with any custom request parameters
        if data.get("condition"):
            profile["disease_condition"] = data["condition"]
            profile["condition"] = data["condition"]
        if data.get("goal"):
            profile["health_goals"] = data["goal"]
            profile["goal"] = data["goal"]
        if data.get("dietary_preferences"):
            profile["dietary_preferences"] = data["dietary_preferences"]
        if data.get("cuisine"):
            profile["cuisine"] = data["cuisine"]

        custom_notes = data.get("notes", "")
        day_number = int(data.get("day_number", 1))

        plan = ai_engine.generate_clinical_diet_plan(profile, custom_notes=custom_notes, day_number=day_number)

        # Save to diet_plans table
        cursor.execute("UPDATE diet_plans SET is_active = 0 WHERE user_id = ?", (user_id,))
        cursor.execute("""
            INSERT INTO diet_plans (
                user_id, title, health_condition, goal, dietary_preference,
                daily_calories, protein_g, carbs_g, fats_g, water_liters, water_glasses,
                meal_schedule_json, clinical_guidelines_json, is_active
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
        """, (
            user_id,
            plan["title"],
            plan["condition"],
            plan["goal"],
            plan["dietary_preference"],
            plan["targets"]["daily_calories"],
            plan["targets"]["protein_g"],
            plan["targets"]["carbs_g"],
            plan["targets"]["fats_g"],
            plan["targets"]["water_liters"],
            plan["targets"]["water_glasses"],
            json.dumps(plan["meals"]),
            json.dumps(plan["clinical_guidelines"])
        ))
        db.commit()
        plan["id"] = cursor.lastrowid

        return jsonify({"diet_plan": plan}), 200

    @app.route("/api/ai/active-diet-plan", methods=["GET"])
    @login_required
    def api_get_active_diet_plan():
        user_id = session["user_id"]
        db = get_db()
        cursor = db.cursor()
        cursor.execute("""
            SELECT * FROM diet_plans WHERE user_id = ? AND is_active = 1 ORDER BY id DESC LIMIT 1
        """, (user_id,))
        row = cursor.fetchone()
        if not row:
            # Generate a default one based on current profile
            cursor.execute("""
                SELECT * FROM health_records WHERE user_id = ? ORDER BY created_at DESC, id DESC LIMIT 1
            """, (user_id,))
            latest = cursor.fetchone()
            profile = dict(latest) if latest else {}
            plan = ai_engine.generate_clinical_diet_plan(profile)
            return jsonify({"diet_plan": plan}), 200

        record = dict(row)
        plan = {
            "id": record["id"],
            "title": record["title"],
            "condition": record["health_condition"],
            "goal": record["goal"],
            "dietary_preference": record["dietary_preference"],
            "targets": {
                "daily_calories": record["daily_calories"],
                "protein_g": record["protein_g"],
                "carbs_g": record["carbs_g"],
                "fats_g": record["fats_g"],
                "water_liters": record["water_liters"],
                "water_glasses": record["water_glasses"]
            },
            "meals": json.loads(record["meal_schedule_json"]),
            "clinical_guidelines": json.loads(record["clinical_guidelines_json"]),
            "created_at": record["created_at"]
        }
        return jsonify({"diet_plan": plan}), 200

    @app.route("/api/ai/chat-history", methods=["GET"])
    @login_required
    def api_get_chat_history():
        user_id = session["user_id"]
        db = get_db()
        cursor = db.cursor()
        cursor.execute("""
            SELECT id, role, content, meta_json, created_at
            FROM ai_chat_messages
            WHERE user_id = ?
            ORDER BY id ASC
        """, (user_id,))
        rows = cursor.fetchall()
        return jsonify({"messages": [dict(r) for r in rows]}), 200

    @app.route("/api/ai/clear-chat", methods=["POST"])
    @login_required
    def api_clear_chat():
        user_id = session["user_id"]
        db = get_db()
        cursor = db.cursor()
        cursor.execute("DELETE FROM ai_chat_messages WHERE user_id = ?", (user_id,))
        db.commit()
        return jsonify({"message": "Chat history cleared."}), 200

    # ---------------------------------------------------------
    # Weekly Body Check-In & Evolution Comparison Endpoints
    # ---------------------------------------------------------
    @app.route("/api/evolution/checkin", methods=["POST"])
    @login_required
    def api_evolution_checkin():
        data = request.get_json(silent=True) or {}
        user_id = session["user_id"]
        db = get_db()
        cursor = db.cursor()

        try:
            # Fetch baseline and previous record
            cursor.execute("SELECT * FROM health_records WHERE user_id = ? ORDER BY created_at ASC, id ASC LIMIT 1", (user_id,))
            base_row = cursor.fetchone()
            baseline_record = dict(base_row) if base_row else None

            cursor.execute("SELECT * FROM health_records WHERE user_id = ? ORDER BY created_at DESC, id DESC LIMIT 1", (user_id,))
            prev_row = cursor.fetchone()
            previous_record = dict(prev_row) if prev_row else None

            cursor.execute("SELECT COUNT(*) as count FROM health_records WHERE user_id = ?", (user_id,))
            count = cursor.fetchone()["count"]
            week_number = count + 1

            # Prepare check-in input data
            height_cm = float(data.get("height_cm") or (previous_record["height_cm"] if previous_record else 170))
            age = int(data.get("age") or (previous_record["age"] if previous_record else 25))
            gender = str(data.get("gender") or (previous_record["gender"] if previous_record else "other"))
            condition = str(data.get("condition") or (previous_record["disease_condition"] if previous_record else "none"))
            goals = str(data.get("goal") or (previous_record["health_goals"] if previous_record else "general-health"))

            checkin_input = {
                "age": age,
                "gender": gender,
                "height_cm": height_cm,
                "weight_kg": float(data.get("weight_kg")),
                "sleep_hours": float(data.get("sleep_hours", 7.5)),
                "exercise_minutes": int(data.get("exercise_minutes", 30)),
                "activity_level": str(data.get("activity_level", "moderate")),
                "energy_level": int(data.get("energy_level", 7)),
                "symptoms": str(data.get("symptoms", "")),
                "notes": str(data.get("notes", "")),
                "goal": goals
            }

            # Process through Evolution Engine
            evolution = process_weekly_checkin(checkin_input, previous_record, baseline_record)

            # Insert into database
            cursor.execute("""
                INSERT INTO health_records (
                    user_id, checkin_type, week_number, age, gender, height_cm, weight_kg,
                    activity_level, sleep_hours, exercise_minutes, exercise_hours,
                    disease_condition, health_goals, dietary_preferences,
                    bmi, bmi_category, lifestyle_score, lifestyle_category,
                    energy_level, notes, symptoms, delta_weight, delta_bmi, delta_lifestyle
                ) VALUES (?, 'weekly', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                user_id, week_number, age, gender, height_cm, evolution["weight_kg"],
                checkin_input["activity_level"], checkin_input["sleep_hours"],
                checkin_input["exercise_minutes"], evolution["exercise_hours"],
                condition, goals, previous_record.get("dietary_preferences", "[]") if previous_record else "[]",
                evolution["bmi"], evolution["bmi_category"],
                evolution["lifestyle_score"], evolution["lifestyle_category"],
                evolution["energy_level"], checkin_input["notes"], checkin_input["symptoms"],
                evolution["delta_weight_base"], evolution["delta_bmi_base"], evolution["delta_score_base"]
            ))
            db.commit()
            evolution["record_id"] = cursor.lastrowid
            evolution["week_number"] = week_number

            return jsonify({"evolution": evolution}), 201

        except ValueError as e:
            return jsonify({"error": f"Invalid check-in data: {str(e)}"}), 400
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    @app.route("/api/evolution/transformation", methods=["GET"])
    @login_required
    def api_get_transformation():
        user_id = session["user_id"]
        db = get_db()
        cursor = db.cursor()

        cursor.execute("SELECT * FROM health_records WHERE user_id = ? ORDER BY created_at ASC, id ASC LIMIT 1", (user_id,))
        base_row = cursor.fetchone()
        baseline = dict(base_row) if base_row else None

        cursor.execute("SELECT * FROM health_records WHERE user_id = ? ORDER BY created_at DESC, id DESC LIMIT 1", (user_id,))
        latest_row = cursor.fetchone()
        latest = dict(latest_row) if latest_row else None

        cursor.execute("SELECT * FROM health_records WHERE user_id = ? ORDER BY created_at DESC, id DESC LIMIT 2", (user_id,))
        rows = cursor.fetchall()
        prev = dict(rows[1]) if len(rows) > 1 else baseline

        if not latest:
            return jsonify({"transformation": None}), 200

        evolution = process_weekly_checkin(latest, prev, baseline)
        return jsonify({
            "transformation": {
                "latest": latest,
                "baseline": baseline,
                "previous": prev,
                "evolution": evolution
            }
        }), 200

    @app.route("/api/evolution/trends", methods=["GET"])
    @login_required
    def api_get_trends():
        user_id = session["user_id"]
        db = get_db()
        cursor = db.cursor()
        cursor.execute("""
            SELECT id, checkin_type, week_number, weight_kg, bmi, lifestyle_score,
                   sleep_hours, exercise_minutes, energy_level, created_at
            FROM health_records
            WHERE user_id = ?
            ORDER BY created_at ASC, id ASC
        """, (user_id,))
        rows = cursor.fetchall()
        return jsonify({"trends": [dict(r) for r in rows]}), 200

    # ---------------------------------------------------------
    # Meal Planner & Recipes Endpoints
    # ---------------------------------------------------------
    @app.route("/api/meals/week-plan", methods=["GET"])
    def api_get_week_plan():
        user_id = session.get("user_id")
        cuisine = request.args.get("cuisine", "")
        db = get_db()
        cursor = db.cursor()
        
        profile = {}
        if user_id:
            cursor.execute("SELECT * FROM health_records WHERE user_id = ? ORDER BY created_at DESC, id DESC LIMIT 1", (user_id,))
            row = cursor.fetchone()
            if row:
                profile = dict(row)
        
        if cuisine:
            profile["cuisine"] = cuisine

        days_data = []
        day_names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        for day_num in range(1, 8):
            day_plan = ai_engine.generate_clinical_diet_plan(profile, day_number=day_num)
            days_data.append({
                "day_number": day_num,
                "day_name": day_names[day_num - 1],
                "targets": day_plan["targets"],
                "meals": day_plan["meals"],
                "cuisine": day_plan.get("cuisine", "Indian / Gujarati"),
                "summary": day_plan.get("summary", "")
            })
            
        return jsonify({"week_plan": days_data}), 200

    @app.route("/api/meals/recipes", methods=["GET"])
    def api_get_all_recipes():
        recipes = ai_engine.get_all_recipes_summary()
        return jsonify({"recipes": recipes, "total": len(recipes)}), 200

    @app.route("/api/meals/recipe", methods=["GET"])
    def api_get_recipe():
        dish = request.args.get("dish", "khichdi")
        servings = request.args.get("servings", type=int)
        recipe_data = ai_engine.get_recipe_for_dish(dish, servings=servings)
        return jsonify({"recipe": recipe_data}), 200

    @app.route("/api/meals/apply-diet-plan", methods=["POST"])
    @login_required
    def api_apply_diet_plan():
        user_id = session["user_id"]
        db = get_db()
        cursor = db.cursor()

        # Retrieve active plan
        cursor.execute("SELECT * FROM diet_plans WHERE user_id = ? AND is_active = 1 ORDER BY id DESC LIMIT 1", (user_id,))
        row = cursor.fetchone()
        if not row:
            return jsonify({"error": "No active diet plan found. Please generate one with the AI Nutritionist first."}), 404

        plan = dict(row)
        meals = json.loads(plan["meal_schedule_json"])

        # Populate grocery list with ingredients from meals
        for meal in meals:
            for ing in meal.get("ingredients", []):
                cursor.execute("""
                    INSERT INTO grocery_items (user_id, item_name, category)
                    VALUES (?, ?, 'fresh')
                """, (user_id, ing))

        db.commit()
        return jsonify({
            "message": "Diet plan applied to your Meal Planner and ingredients added to your Grocery List!",
            "meal_count": len(meals)
        }), 200

    # ---------------------------------------------------------
    # Grocery List Endpoints
    # ---------------------------------------------------------
    @app.route("/api/grocery/list", methods=["GET"])
    @login_required
    def api_get_grocery_list():
        user_id = session["user_id"]
        db = get_db()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM grocery_items WHERE user_id = ? ORDER BY completed ASC, id DESC", (user_id,))
        items = [dict(r) for r in cursor.fetchall()]
        return jsonify({"items": items}), 200

    @app.route("/api/grocery/add", methods=["POST"])
    @login_required
    def api_add_grocery():
        data = request.get_json(silent=True) or {}
        item_name = str(data.get("item_name", "")).strip()
        if not item_name:
            return jsonify({"error": "Item name is required"}), 400

        user_id = session["user_id"]
        db = get_db()
        cursor = db.cursor()
        cursor.execute("INSERT INTO grocery_items (user_id, item_name, category) VALUES (?, ?, ?)",
                       (user_id, item_name, data.get("category", "produce")))
        db.commit()
        return jsonify({"id": cursor.lastrowid, "item_name": item_name}), 201

    @app.route("/api/grocery/toggle", methods=["POST"])
    @login_required
    def api_toggle_grocery():
        data = request.get_json(silent=True) or {}
        item_id = data.get("id")
        user_id = session["user_id"]
        db = get_db()
        cursor = db.cursor()
        cursor.execute("UPDATE grocery_items SET completed = CASE WHEN completed = 1 THEN 0 ELSE 1 END WHERE id = ? AND user_id = ?",
                       (item_id, user_id))
        db.commit()
        return jsonify({"success": True}), 200

    @app.route("/api/grocery/clear-completed", methods=["POST"])
    @login_required
    def api_clear_completed_grocery():
        user_id = session["user_id"]
        db = get_db()
        cursor = db.cursor()
        cursor.execute("DELETE FROM grocery_items WHERE user_id = ? AND completed = 1", (user_id,))
        db.commit()
        return jsonify({"message": "Completed items cleared"}), 200

    # ---------------------------------------------------------
    # Dashboard Aggregation Stats
    # ---------------------------------------------------------
    @app.route("/api/stats/dashboard-summary", methods=["GET"])
    def api_dashboard_summary():
        user_id = session.get("user_id")
        db = get_db()
        cursor = db.cursor()

        if not user_id:
            # Default demo summary for guest preview
            return jsonify({
                "user": {"name": "Guest User", "is_guest": True},
                "latest_assessment": {
                    "bmi": 22.4, "bmi_category": "Healthy Weight",
                    "lifestyle_score": 85, "lifestyle_category": "Optimal Vitality",
                    "sleep_hours": 7.5, "exercise_minutes": 45, "exercise_hours": 0.75
                },
                "targets": {
                    "daily_calories": 2000, "protein_g": 130,
                    "carbs_g": 210, "fats_g": 65, "water_liters": 2.8, "water_glasses": 11
                },
                "active_diet_plan": {
                    "title": "Vitality & Longevity Protocol",
                    "condition": "General Vitality",
                    "goal": "Healthy Weight & Energy"
                },
                "checkin_count": 1
            }), 200

        # Authenticated user aggregation
        user = get_user_by_id(user_id, app.config["DATABASE"])

        cursor.execute("SELECT * FROM health_records WHERE user_id = ? ORDER BY created_at DESC, id DESC LIMIT 1", (user_id,))
        latest_row = cursor.fetchone()
        latest_assessment = dict(latest_row) if latest_row else None

        cursor.execute("SELECT * FROM diet_plans WHERE user_id = ? AND is_active = 1 ORDER BY id DESC LIMIT 1", (user_id,))
        plan_row = cursor.fetchone()

        cursor.execute("SELECT COUNT(*) as count FROM health_records WHERE user_id = ?", (user_id,))
        checkin_count = cursor.fetchone()["count"]

        if plan_row:
            plan_rec = dict(plan_row)
            targets = {
                "daily_calories": plan_rec["daily_calories"],
                "protein_g": plan_rec["protein_g"],
                "carbs_g": plan_rec["carbs_g"],
                "fats_g": plan_rec["fats_g"],
                "water_liters": plan_rec["water_liters"],
                "water_glasses": plan_rec["water_glasses"]
            }
            active_plan = {
                "title": plan_rec["title"],
                "condition": plan_rec["health_condition"],
                "goal": plan_rec["goal"]
            }
        else:
            targets = ai_engine.calculate_exact_nutrition_targets(latest_assessment or {})
            active_plan = None

        return jsonify({
            "user": user,
            "latest_assessment": latest_assessment,
            "targets": targets,
            "active_diet_plan": active_plan,
            "checkin_count": checkin_count
        }), 200

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
