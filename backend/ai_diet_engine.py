"""
AI Nutritionist Engine: Culturally-Grounded Indian & Gujarati Meal Planning,
Personalized Macro Calculation, Multi-Day Variety, Recipe Generation, and Natural Language Support.
"""
import os
import json
import urllib.request
import urllib.error
from backend.web_search_engine import WebSearchEngine
from backend.gujarati_recipes import get_gujarati_recipes

class AIDietEngine:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
        self.web_search_engine = WebSearchEngine()

    def calculate_exact_nutrition_targets(self, user_stats):
        """
        Calculates exact BMR, TDEE, adjusted Calorie goal, Protein (g), Carbs (g),
        Fats (g), and Water (Liters & Glasses) based on precision clinical formulas.
        """
        age = int(user_stats.get("age", 28))
        gender = str(user_stats.get("gender", "male")).lower().strip()
        height_cm = float(user_stats.get("height_cm") or user_stats.get("height", 175))
        weight_kg = float(user_stats.get("weight_kg") or user_stats.get("weight", 70))
        activity = str(user_stats.get("activity_level") or user_stats.get("activity", "moderate")).lower().strip()
        goal = str(user_stats.get("goal") or user_stats.get("health_goals", "general-health")).lower().strip()
        condition = str(user_stats.get("condition") or user_stats.get("disease_condition", "none")).lower().strip()
        dietary_prefs = user_stats.get("dietary_preferences") or user_stats.get("restrictions") or []
        if isinstance(dietary_prefs, str):
            try:
                dietary_prefs = json.loads(dietary_prefs)
            except Exception:
                dietary_prefs = [dietary_prefs]

        # 1. Mifflin-St Jeor BMR
        if gender == "male":
            bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) + 5
        elif gender == "female":
            bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) - 161
        else:
            bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) - 78

        # 2. Activity Multiplier
        activity_factors = {
            "sedentary": 1.2,
            "light": 1.375,
            "moderate": 1.55,
            "active": 1.725,
            "very_active": 1.9
        }
        factor = activity_factors.get(activity, 1.5)
        tdee = round(bmr * factor)

        # 3. Caloric Adjustment by Goal & Condition
        is_keto = any("keto" in str(p).lower() for p in dietary_prefs)
        is_low_carb = any("low-carb" in str(p).lower() or "low carb" in str(p).lower() for p in dietary_prefs) or "diabetes" in condition or "pcos" in condition

        if "weight-loss" in goal or "weight loss" in goal or "lose" in goal:
            daily_calories = max(tdee - 450, 1300 if gender == "female" else 1500)
            protein_ratio_per_kg = 1.8  # preserve lean mass in deficit
        elif "muscle-gain" in goal or "muscle gain" in goal or "bulk" in goal:
            daily_calories = tdee + 350
            protein_ratio_per_kg = 2.0  # hypertrophy support
        elif "manage-condition" in goal or condition != "none":
            daily_calories = tdee - 150 if weight_kg > (25.0 * ((height_cm/100)**2)) else tdee
            protein_ratio_per_kg = 1.6
        else:
            daily_calories = tdee
            protein_ratio_per_kg = 1.4

        # 4. Protein Target (g)
        protein_g = round(weight_kg * protein_ratio_per_kg)
        protein_cals = protein_g * 4

        # 5. Fats & Carbs Distribution
        if is_keto:
            fat_cals = daily_calories * 0.70
            fats_g = round(fat_cals / 9)
            carbs_cals = max(daily_calories - protein_cals - fat_cals, daily_calories * 0.05)
            carbs_g = round(carbs_cals / 4)
        elif is_low_carb:
            fat_cals = daily_calories * 0.35
            fats_g = round(fat_cals / 9)
            carbs_cals = daily_calories - protein_cals - fat_cals
            carbs_g = max(round(carbs_cals / 4), 60)
        else:
            fat_cals = daily_calories * 0.30
            fats_g = round(fat_cals / 9)
            carbs_cals = daily_calories - protein_cals - fat_cals
            carbs_g = max(round(carbs_cals / 4), 100)

        # 6. Water Intake Target (35ml / kg + exercise allowance)
        exercise_mins = float(user_stats.get("exercise_minutes", 30))
        exercise_water_ml = (exercise_mins / 30.0) * 350.0
        total_water_ml = (weight_kg * 35.0) + exercise_water_ml
        if protein_g > 120:
            total_water_ml += 300
        water_liters = round(total_water_ml / 1000.0, 1)
        water_glasses = round(water_liters / 0.25)

        return {
            "bmr": round(bmr),
            "tdee": tdee,
            "daily_calories": int(daily_calories),
            "protein_g": int(protein_g),
            "carbs_g": int(carbs_g),
            "fats_g": int(fats_g),
            "water_liters": float(water_liters),
            "water_glasses": int(water_glasses)
        }

    def detect_cuisine_preference(self, user_stats, custom_notes=""):
        """
        Determines the cuisine preference: 'gujarati', 'indian', 'north_indian', 'south_indian', 'jain', or 'international'.
        Defaults to Indian / Gujarati unless explicitly requested otherwise.
        """
        text = f"{user_stats.get('cuisine', '')} {user_stats.get('dietary_preferences', '')} {custom_notes}".lower()
        if "jain" in text:
            return "jain"
        if "gujarati" in text or "gujarat" in text or "thepla" in text or "dhokla" in text or "khichdi" in text:
            return "gujarati"
        if "south indian" in text or "south-indian" in text or "idli" in text or "dosa" in text:
            return "south_indian"
        if "north indian" in text or "north-indian" in text or "punjabi" in text:
            return "north_indian"
        if any(w in text for w in ["international", "western", "italian", "mexican", "continental", "mediterranean"]):
            return "international"
        # Default is authentic Indian (with Western/Gujarati staples)
        return "gujarati"

    def generate_clinical_diet_plan(self, user_stats, custom_notes="", day_number=1):
        """
        Generates a comprehensive, culturally-grounded diet plan with exact meals,
        superfoods, foods to avoid, nutrient timing, and realistic home cooking guidance.
        Supports rotating multi-day variety across days (day_number 1 to 7).
        """
        targets = self.calculate_exact_nutrition_targets(user_stats)
        condition = str(user_stats.get("condition") or user_stats.get("disease_condition", "General Health")).strip()
        goal = str(user_stats.get("goal") or user_stats.get("health_goals", "Healthy Living")).replace("-", " ").title()
        dietary_prefs = user_stats.get("dietary_preferences") or user_stats.get("restrictions") or []
        if isinstance(dietary_prefs, str):
            try:
                dietary_prefs = json.loads(dietary_prefs)
            except Exception:
                dietary_prefs = [dietary_prefs]

        cuisine = self.detect_cuisine_preference(user_stats, custom_notes)
        diet_str = ", ".join(dietary_prefs) if dietary_prefs else ("Vegetarian" if cuisine in ["gujarati", "jain"] else "Balanced Indian Home Diet")

        # Check if Gemini API is available for generative customization
        if self.api_key:
            gemini_plan = self._generate_gemini_diet_plan(user_stats, targets, custom_notes, cuisine, day_number)
            if gemini_plan:
                return gemini_plan

        # Algorithmic Indian & Regional Meal Generator
        is_vegan = any("vegan" in str(p).lower() for p in dietary_prefs)
        is_non_veg = any(p in str(dietary_prefs).lower() for p in ["non-veg", "non_veg", "chicken", "meat", "eggetarian"])
        is_jain = (cuisine == "jain") or any("jain" in str(p).lower() for p in dietary_prefs)
        c_lower = condition.lower()

        # Generate meals with multi-day variety based on cuisine & day_number
        meals = self._build_daily_meal_schedule(targets, cuisine, c_lower, is_non_veg, is_vegan, is_jain, day_number)

        # Regionally & culturally accurate dietary guidelines
        guidelines = self._build_guidelines(condition, goal, cuisine, diet_str)

        return {
            "title": f"Custom {condition.title()} Health Protocol ({cuisine.replace('_', ' ').title()})",
            "condition": condition,
            "goal": goal,
            "dietary_preference": diet_str,
            "cuisine": cuisine.replace("_", " ").title(),
            "day_number": day_number,
            "targets": targets,
            "meals": meals,
            "clinical_guidelines": guidelines,
            "summary": f"Your personalized daily meal plan is calibrated to provide {targets['daily_calories']} kcal, {targets['protein_g']}g Protein, {targets['carbs_g']}g Carbs, {targets['fats_g']}g Fats, and {targets['water_liters']}L Water daily using familiar, affordable Indian home foods."
        }

    def _build_daily_meal_schedule(self, targets, cuisine, condition, is_non_veg, is_vegan, is_jain, day=1):
        """Builds a rich 6-meal daily schedule tailored to Indian households and the selected day."""
        day_idx = (day - 1) % 7

        # -------------------------------------------------------------
        # DAY 1: Poha -> Gujarati Dal, Roti, Shaak, Rice -> Roasted Chana -> Khichdi Kadhi
        # -------------------------------------------------------------
        if day_idx == 0:
            breakfast = {
                "meal": "Breakfast",
                "time": "08:00 AM",
                "name": "Vegetable Poha with Roasted Peanuts & Lemon",
                "dish": "Kanda / Vegetable Poha",
                "description": "Light, easily digestible flattened rice tempered with mustard seeds, curry leaves, green peas, carrots, and crunchy peanuts.",
                "calories": round(targets["daily_calories"] * 0.25),
                "protein_g": round(targets["protein_g"] * 0.25),
                "carbs_g": round(targets["carbs_g"] * 0.28),
                "fats_g": round(targets["fats_g"] * 0.20),
                "ingredients": ["1.5 cups flattened rice (Poha)", "2 tbsp roasted peanuts (for healthy fats & protein)", "1/2 cup finely chopped carrots & green peas", "Fresh coriander, green chillies & fresh lemon juice", "1 tsp cold-pressed peanut/mustard oil for tadka"]
            }
            snack_1 = {
                "meal": "Mid-Morning Refresh",
                "time": "11:00 AM",
                "name": "Fresh Papaya / Mosambi & Soaked Almonds",
                "dish": "Seasonal Fruit & Nuts",
                "description": "Rich in papain digestive enzymes and vitamin C to enhance gut health and metabolic energy.",
                "calories": round(targets["daily_calories"] * 0.10),
                "protein_g": round(targets["protein_g"] * 0.08),
                "carbs_g": round(targets["carbs_g"] * 0.12),
                "fats_g": round(targets["fats_g"] * 0.12),
                "ingredients": ["1 bowl fresh cubed papaya or 1 fresh sweet mosambi", "5-6 soaked and peeled almonds", "1 glass warm water with lemon"]
            }
            lunch = {
                "meal": "Lunch",
                "time": "01:30 PM",
                "name": "Traditional Roti, Gujarati Tuvar Dal, Bhindi Shaak & Steamed Rice",
                "dish": "Rotli-Dal-Bhat-Shaak Thali",
                "description": "Complete wholesome Indian thali with optimal macronutrient ratio. Protein-rich dal paired with fiber-rich seasonal vegetable and cucumber salad.",
                "calories": round(targets["daily_calories"] * 0.35),
                "protein_g": round(targets["protein_g"] * 0.35),
                "carbs_g": round(targets["carbs_g"] * 0.35),
                "fats_g": round(targets["fats_g"] * 0.30),
                "ingredients": ["2-3 soft whole wheat Phulkas/Rotlis (light ghee)", "1 big katori Gujarati Tuvar Dal (light jaggery/lemon balance)", "1 katori spiced Bhindi Sambhariya / seasonal sabzi", "1/2 cup steamed rice", "1 bowl fresh Kachumber salad (cucumber, tomato, coriander)"]
            }
            snack_2 = {
                "meal": "Evening Snack",
                "time": "05:00 PM",
                "name": "Roasted Kala Chana & Spiced Green Tea / Masala Chai",
                "dish": "Roasted Chana & Tea",
                "description": "Crunchy roasted black chickpeas providing slow-burning complex carbs and high plant-based protein without spikes.",
                "calories": round(targets["daily_calories"] * 0.08),
                "protein_g": round(targets["protein_g"] * 0.12),
                "carbs_g": round(targets["carbs_g"] * 0.08),
                "fats_g": round(targets["fats_g"] * 0.10),
                "ingredients": ["1 small bowl roasted kala chana (approx 35g)", "1 cup ginger-cardamom green tea or light milk tea (low sugar)"]
            }
            dinner = {
                "meal": "Dinner",
                "time": "07:45 PM",
                "name": "Moong Dal Vegetable Khichdi with Gujarati Kadhi & Cucumber",
                "dish": "Moong Dal Khichdi & Kadhi",
                "description": "The quintessential gut-healing comfort dinner. Split yellow moong dal with rice, gentle cumin tadka, and probiotic-rich curd kadhi.",
                "calories": round(targets["daily_calories"] * 0.20),
                "protein_g": round(targets["protein_g"] * 0.20),
                "carbs_g": round(targets["carbs_g"] * 0.22),
                "fats_g": round(targets["fats_g"] * 0.18),
                "ingredients": ["1 bowl Moong Dal Khichdi (50:50 dal to rice ratio for high protein)", "1 bowl warm Gujarati Kadhi (tempered with curry leaves & methi seeds)", "Fresh cucumber slices & roasted papad"]
            }
            bedtime = {
                "meal": "Bedtime Recovery",
                "time": "09:45 PM",
                "name": "Golden Haldi Doodh (Warm Turmeric Milk)",
                "dish": "Haldi Doodh",
                "description": "Ancient anti-inflammatory immunity booster that promotes restorative sleep.",
                "calories": 25,
                "protein_g": 1,
                "carbs_g": 3,
                "fats_g": 1,
                "ingredients": ["1 cup warm low-fat milk (or almond milk)", "1/2 tsp pure turmeric (haldi)", "Pinch of black pepper & green cardamom"]
            }

        # -------------------------------------------------------------
        # DAY 2: Methi Thepla -> Paneer Bhurji / Chicken Curry & Roti -> Makhana -> Paneer Pulao
        # -------------------------------------------------------------
        elif day_idx == 1:
            breakfast = {
                "meal": "Breakfast",
                "time": "08:00 AM",
                "name": "Methi Thepla with Low-Fat Curd & Mint Chutney",
                "dish": "Methi Thepla & Dahi",
                "description": "Fresh fenugreek leaves (methi) kneaded with whole wheat flour and besan, cooked on a tawa with minimal oil.",
                "calories": round(targets["daily_calories"] * 0.26),
                "protein_g": round(targets["protein_g"] * 0.26),
                "carbs_g": round(targets["carbs_g"] * 0.27),
                "fats_g": round(targets["fats_g"] * 0.22),
                "ingredients": ["2 soft homemade Methi Theplas", "1 small katori fresh homemade curd (Dahi)", "Homemade mint-coriander green chutney"]
            }
            snack_1 = {
                "meal": "Mid-Morning Refresh",
                "time": "11:00 AM",
                "name": "Spiced Chaas (Buttermilk) with Roasted Jeera & Mint",
                "dish": "Jeera Chaas",
                "description": "Cooling probiotic hydrator that aids digestion and provides light bioavailable calcium.",
                "calories": round(targets["daily_calories"] * 0.06),
                "protein_g": round(targets["protein_g"] * 0.08),
                "carbs_g": round(targets["carbs_g"] * 0.05),
                "fats_g": round(targets["fats_g"] * 0.06),
                "ingredients": ["1 large glass fresh buttermilk (Chaas)", "1/2 tsp roasted cumin powder (Jeera)", "Fresh mint leaves & pinch of black salt (Kala Namak)"]
            }
            lunch = {
                "meal": "Lunch",
                "time": "01:30 PM",
                "name": "Phulka with High-Protein Paneer Bhurji & Yellow Moong Dal" if not is_non_veg else "Phulka with Homestyle Chicken Curry, Moong Dal & Salad",
                "dish": "Paneer / Chicken Roti Thali",
                "description": "High-protein lunch providing essential amino acids to fuel midday energy and muscle maintenance.",
                "calories": round(targets["daily_calories"] * 0.36),
                "protein_g": round(targets["protein_g"] * 0.38),
                "carbs_g": round(targets["carbs_g"] * 0.32),
                "fats_g": round(targets["fats_g"] * 0.32),
                "ingredients": ["2 whole wheat Phulkas", "120g Paneer Bhurji with onions, tomatoes & capsicum" if not is_non_veg else "150g homestyle lean chicken curry", "1 katori yellow Moong Dal Tadka", "1 bowl fresh radish & carrot salad"]
            }
            snack_2 = {
                "meal": "Evening Snack",
                "time": "05:00 PM",
                "name": "Roasted Spiced Makhana (Fox Nuts) & Green Tea",
                "dish": "Roasted Makhana",
                "description": "Crunchy, low-calorie lotus seeds lightly roasted in 1/2 tsp ghee with turmeric and chaat masala.",
                "calories": round(targets["daily_calories"] * 0.09),
                "protein_g": round(targets["protein_g"] * 0.08),
                "carbs_g": round(targets["carbs_g"] * 0.12),
                "fats_g": round(targets["fats_g"] * 0.10),
                "ingredients": ["1 bowl roasted Makhana (approx 25g)", "1/2 tsp pure ghee & pinch of chaat masala", "1 cup green tea or herbal infusion"]
            }
            dinner = {
                "meal": "Dinner",
                "time": "07:45 PM",
                "name": "High-Protein Vegetable Paneer Pulao with Cucumber Mint Raita",
                "dish": "Paneer Pulao & Raita",
                "description": "Aromatic Basmati rice tossed with paneer cubes, green peas, carrots, whole spices, and cooling raita.",
                "calories": round(targets["daily_calories"] * 0.21),
                "protein_g": round(targets["protein_g"] * 0.20),
                "carbs_g": round(targets["carbs_g"] * 0.22),
                "fats_g": round(targets["fats_g"] * 0.20),
                "ingredients": ["1 bowl vegetable paneer pulao (paneer + peas + carrots + basmati rice)", "1 katori fresh cucumber-mint curd raita", "Roasted papad"]
            }
            bedtime = {
                "meal": "Bedtime Recovery",
                "time": "09:45 PM",
                "name": "Warm Saunf (Fennel) & Ajwain Infusion",
                "dish": "Digestive Tea",
                "description": "Gentle carminative blend that prevents bloating and relaxes digestive muscles.",
                "calories": 10,
                "protein_g": 0,
                "carbs_g": 2,
                "fats_g": 0,
                "ingredients": ["1 cup water boiled with 1/2 tsp fennel seeds (Saunf) and pinch of Ajwain"]
            }

        # -------------------------------------------------------------
        # DAY 3: Moong Dal Chilla -> Gujarati Dal Rice & Shaak -> Apple & Peanuts -> Dalia Khichdi
        # -------------------------------------------------------------
        elif day_idx == 2:
            breakfast = {
                "meal": "Breakfast",
                "time": "08:00 AM",
                "name": "Moong Dal Chilla with Grated Paneer & Mint Chutney",
                "dish": "Moong Dal Chilla",
                "description": "Crispy savory crepe made of soaked yellow/green moong dal batter, stuffed with grated paneer and herbs.",
                "calories": round(targets["daily_calories"] * 0.26),
                "protein_g": round(targets["protein_g"] * 0.30),
                "carbs_g": round(targets["carbs_g"] * 0.24),
                "fats_g": round(targets["fats_g"] * 0.20),
                "ingredients": ["2 medium Moong Dal Chillas (split yellow moong)", "30g fresh grated paneer stuffing", "Homemade mint-coriander green chutney"]
            }
            snack_1 = {
                "meal": "Mid-Morning",
                "time": "11:00 AM",
                "name": "Fresh Sweet Pomegranate (Anar) & 2 Walnuts",
                "dish": "Anar & Walnuts",
                "description": "Potent polyphenol antioxidant booster supporting vascular health and steady blood flow.",
                "calories": round(targets["daily_calories"] * 0.10),
                "protein_g": round(targets["protein_g"] * 0.06),
                "carbs_g": round(targets["carbs_g"] * 0.14),
                "fats_g": round(targets["fats_g"] * 0.12),
                "ingredients": ["1 small bowl fresh pomegranate seeds (Anar)", "2 whole raw walnuts"]
            }
            lunch = {
                "meal": "Lunch",
                "time": "01:30 PM",
                "name": "Phulka with Gujarati Dal, Lauki Chana Dal Shaak & Steamed Rice",
                "dish": "Lauki Chana Dal Thali",
                "description": "Bottle gourd (lauki) paired with chana dal for dual fiber and protein, accompanied by hot phulkas.",
                "calories": round(targets["daily_calories"] * 0.35),
                "protein_g": round(targets["protein_g"] * 0.32),
                "carbs_g": round(targets["carbs_g"] * 0.36),
                "fats_g": round(targets["fats_g"] * 0.28),
                "ingredients": ["2 whole wheat Phulkas", "1 bowl Lauki Chana Dal Shaak (bottle gourd + Bengal gram)", "1 katori Gujarati Tuvar Dal", "1/2 cup steamed rice", "Fresh lemon and cucumber slices"]
            }
            snack_2 = {
                "meal": "Evening Snack",
                "time": "05:00 PM",
                "name": "Moong Sprouts Chaat with Chopped Tomatoes & Lemon",
                "dish": "Sprouts Chaat",
                "description": "Living enzymatic nutrition with high fiber, vitamins, and protein with tangy chaat masala.",
                "calories": round(targets["daily_calories"] * 0.10),
                "protein_g": round(targets["protein_g"] * 0.12),
                "carbs_g": round(targets["carbs_g"] * 0.10),
                "fats_g": round(targets["fats_g"] * 0.08),
                "ingredients": ["1 bowl boiled/steamed green moong sprouts", "Chopped onions, tomatoes, green chillies & fresh coriander", "Fresh lemon juice & pinch of rock salt"]
            }
            dinner = {
                "meal": "Dinner",
                "time": "07:45 PM",
                "name": "Broken Wheat (Dalia) Vegetable Khichdi with Curd",
                "dish": "Dalia Khichdi",
                "description": "High-fiber broken wheat slow-cooked with yellow moong dal, carrots, beans, and soothing cumin.",
                "calories": round(targets["daily_calories"] * 0.20),
                "protein_g": round(targets["protein_g"] * 0.18),
                "carbs_g": round(targets["carbs_g"] * 0.22),
                "fats_g": round(targets["fats_g"] * 0.18),
                "ingredients": ["1 bowl Vegetable Dalia Khichdi", "1 small katori fresh curd", "Cucumber salad"]
            }
            bedtime = {
                "meal": "Bedtime Drink",
                "time": "09:45 PM",
                "name": "Warm Golden Haldi Doodh",
                "dish": "Turmeric Milk",
                "description": "Soothes joints and muscle tissues before restful sleep.",
                "calories": 25,
                "protein_g": 1,
                "carbs_g": 3,
                "fats_g": 1,
                "ingredients": ["1 cup warm milk with 1/2 tsp turmeric & black pepper"]
            }

        # -------------------------------------------------------------
        # DAY 4: Steamed Khaman Dhokla -> Bajra No Rotlo & Ringna No Oro -> Fruit -> Light Sabzi Roti
        # -------------------------------------------------------------
        elif day_idx == 3:
            breakfast = {
                "meal": "Breakfast",
                "time": "08:00 AM",
                "name": "Steamed Khaman / Khatta Dhokla with Green Chutney",
                "dish": "Steamed Dhokla",
                "description": "Fermented, steamed gram flour cakes tempered with mustard seeds, sesame, and fresh coriander.",
                "calories": round(targets["daily_calories"] * 0.24),
                "protein_g": round(targets["protein_g"] * 0.22),
                "carbs_g": round(targets["carbs_g"] * 0.28),
                "fats_g": round(targets["fats_g"] * 0.18),
                "ingredients": ["3-4 pieces steamed Dhokla", "2 tbsp mint-coriander green chutney", "1 glass warm water with lemon"]
            }
            snack_1 = {
                "meal": "Mid-Morning",
                "time": "11:00 AM",
                "name": "Crisp Apple Slices with Roasted Peanuts",
                "dish": "Apple & Peanuts",
                "description": "Pectin fiber paired with healthy plant fats for sustained energy.",
                "calories": round(targets["daily_calories"] * 0.10),
                "protein_g": round(targets["protein_g"] * 0.08),
                "carbs_g": round(targets["carbs_g"] * 0.12),
                "fats_g": round(targets["fats_g"] * 0.12),
                "ingredients": ["1 medium fresh apple", "15g roasted unsalted peanuts"]
            }
            lunch = {
                "meal": "Lunch",
                "time": "01:30 PM",
                "name": "Bajra No Rotlo (Millet Roti) with Roasted Baingan Bharta (Ringna No Oro) & Chaas",
                "dish": "Kathiyawadi Rotlo & Oro",
                "description": "Traditional Western Indian supermeal. Iron and magnesium rich pearl millet flatbread with wood-roasted eggplant and cooling buttermilk.",
                "calories": round(targets["daily_calories"] * 0.36),
                "protein_g": round(targets["protein_g"] * 0.34),
                "carbs_g": round(targets["carbs_g"] * 0.35),
                "fats_g": round(targets["fats_g"] * 0.32),
                "ingredients": ["1 warm Bajra No Rotlo with 1/2 tsp ghee", "1 big katori Ringna No Oro (smoky roasted eggplant sabzi with green garlic)", "1 large glass spiced Chaas", "Fresh spring onion & green chillies"]
            }
            snack_2 = {
                "meal": "Evening Snack",
                "time": "05:00 PM",
                "name": "Roasted Kala Chana & Green Tea",
                "dish": "Roasted Chana",
                "description": "Low glycemic protein crunch to prevent late afternoon fatigue.",
                "calories": round(targets["daily_calories"] * 0.08),
                "protein_g": round(targets["protein_g"] * 0.10),
                "carbs_g": round(targets["carbs_g"] * 0.08),
                "fats_g": round(targets["fats_g"] * 0.08),
                "ingredients": ["1 small katori roasted black chana", "1 cup organic green tea with cardamom"]
            }
            dinner = {
                "meal": "Dinner",
                "time": "07:45 PM",
                "name": "Phulka with Turai (Ridge Gourd) Moong Dal Shaak & Curd",
                "dish": "Light Roti & Shaak",
                "description": "Very light, easily digestible ridge gourd cooked with yellow moong dal and mild spices.",
                "calories": round(targets["daily_calories"] * 0.20),
                "protein_g": round(targets["protein_g"] * 0.20),
                "carbs_g": round(targets["carbs_g"] * 0.22),
                "fats_g": round(targets["fats_g"] * 0.16),
                "ingredients": ["2 soft Phulkas", "1 bowl Turai Moong Dal Shaak", "1 small katori fresh curd", "Tomato cucumber salad"]
            }
            bedtime = {
                "meal": "Bedtime Drink",
                "time": "09:45 PM",
                "name": "Warm Chamomile & Cinnamon Brew",
                "dish": "Herbal Tea",
                "description": "Promotes deep metabolic rest.",
                "calories": 10,
                "protein_g": 0,
                "carbs_g": 2,
                "fats_g": 0,
                "ingredients": ["1 cup steeped chamomile or cinnamon tea"]
            }

        # -------------------------------------------------------------
        # DAY 5: Vegetable Upma -> Palak Paneer & Roti -> Chaas -> Light Khichdi Kadhi
        # -------------------------------------------------------------
        elif day_idx == 4:
            breakfast = {
                "meal": "Breakfast",
                "time": "08:00 AM",
                "name": "Vegetable Semolina/Rava Upma with Roasted Peanuts",
                "dish": "Vegetable Upma",
                "description": "Hearty roasted semolina cooked with ginger, mustard seeds, green chillies, carrots, peas, and roasted peanuts.",
                "calories": round(targets["daily_calories"] * 0.25),
                "protein_g": round(targets["protein_g"] * 0.24),
                "carbs_g": round(targets["carbs_g"] * 0.28),
                "fats_g": round(targets["fats_g"] * 0.20),
                "ingredients": ["1 plate Vegetable Upma", "1 tbsp roasted peanuts", "Fresh coriander and dash of lemon juice"]
            }
            snack_1 = {
                "meal": "Mid-Morning",
                "time": "11:00 AM",
                "name": "Fresh Seasonal Guava (Amrood) with Chaat Masala",
                "dish": "Guava Slices",
                "description": "One of the richest natural sources of dietary fiber and Vitamin C.",
                "calories": round(targets["daily_calories"] * 0.08),
                "protein_g": round(targets["protein_g"] * 0.05),
                "carbs_g": round(targets["carbs_g"] * 0.12),
                "fats_g": 0,
                "ingredients": ["1 ripe medium Guava sliced", "Pinch of black salt & chaat masala"]
            }
            lunch = {
                "meal": "Lunch",
                "time": "01:30 PM",
                "name": "Phulka with Palak Paneer, Yellow Moong Dal & Steamed Rice" if not is_non_veg else "Phulka with Palak Chicken, Moong Dal & Steamed Rice",
                "dish": "Palak Paneer / Chicken Thali",
                "description": "Iron-dense spinach curry with fresh paneer cubes, served with yellow dal and soft phulkas.",
                "calories": round(targets["daily_calories"] * 0.36),
                "protein_g": round(targets["protein_g"] * 0.38),
                "carbs_g": round(targets["carbs_g"] * 0.32),
                "fats_g": round(targets["fats_g"] * 0.32),
                "ingredients": ["2 whole wheat Phulkas", "1 bowl Palak Paneer (100g paneer in fresh spinach puree)" if not is_non_veg else "1 bowl Palak Chicken", "1 katori Moong Dal", "1/2 cup steamed rice", "Fresh salad"]
            }
            snack_2 = {
                "meal": "Evening Snack",
                "time": "05:00 PM",
                "name": "Spiced Jeera Chaas & Roasted Makhana",
                "dish": "Chaas & Makhana",
                "description": "Hydrating and light mineral-rich snack.",
                "calories": round(targets["daily_calories"] * 0.09),
                "protein_g": round(targets["protein_g"] * 0.09),
                "carbs_g": round(targets["carbs_g"] * 0.08),
                "fats_g": round(targets["fats_g"] * 0.08),
                "ingredients": ["1 large glass spiced Chaas", "1 small katori roasted Makhana"]
            }
            dinner = {
                "meal": "Dinner",
                "time": "07:45 PM",
                "name": "Light Moong Dal Khichdi with Gujarati Kadhi & Salad",
                "dish": "Khichdi & Kadhi",
                "description": "Soothing, gentle dinner that supports gut microflora and sound sleep.",
                "calories": round(targets["daily_calories"] * 0.20),
                "protein_g": round(targets["protein_g"] * 0.20),
                "carbs_g": round(targets["carbs_g"] * 0.22),
                "fats_g": round(targets["fats_g"] * 0.18),
                "ingredients": ["1 bowl Moong Dal Khichdi", "1 bowl warm Kadhi", "Cucumber tomato salad"]
            }
            bedtime = {
                "meal": "Bedtime Recovery",
                "time": "09:45 PM",
                "name": "Warm Haldi Doodh (Turmeric Milk)",
                "dish": "Haldi Doodh",
                "description": "Deep cellular restorative tonic.",
                "calories": 25,
                "protein_g": 1,
                "carbs_g": 3,
                "fats_g": 1,
                "ingredients": ["1 cup warm milk with turmeric & green cardamom"]
            }

        # -------------------------------------------------------------
        # DAY 6: Besan Chilla -> Gobi Matar Shaak, Dal, Rice -> Handvo -> Light Khichdi
        # -------------------------------------------------------------
        elif day_idx == 5:
            breakfast = {
                "meal": "Breakfast",
                "time": "08:00 AM",
                "name": "Besan Chilla (Gram Flour Crepe) with Ajwain & Coriander",
                "dish": "Besan Chilla",
                "description": "Protein-dense chickpea flour pancake cooked with grated onions, tomatoes, ajwain, and mint chutney.",
                "calories": round(targets["daily_calories"] * 0.26),
                "protein_g": round(targets["protein_g"] * 0.28),
                "carbs_g": round(targets["carbs_g"] * 0.26),
                "fats_g": round(targets["fats_g"] * 0.20),
                "ingredients": ["2 medium Besan Chillas", "Grated onions, tomatoes & fresh coriander", "2 tbsp homemade green chutney"]
            }
            snack_1 = {
                "meal": "Mid-Morning",
                "time": "11:00 AM",
                "name": "Fresh Sweet Mosambi Juice (With Pulp) / 1 Orange",
                "dish": "Citrus Fruit",
                "description": "High in natural bioflavonoids and electrolyte balance.",
                "calories": round(targets["daily_calories"] * 0.08),
                "protein_g": round(targets["protein_g"] * 0.04),
                "carbs_g": round(targets["carbs_g"] * 0.12),
                "fats_g": 0,
                "ingredients": ["1 fresh Mosambi or Orange", "4-5 soaked almonds"]
            }
            lunch = {
                "meal": "Lunch",
                "time": "01:30 PM",
                "name": "Phulka with Gobi Matar Shaak, Gujarati Tuvar Dal & Rice",
                "dish": "Gobi Matar Dal Thali",
                "description": "Cauliflower and green peas sabzi with sweet-sour Gujarati dal and hot rotlis.",
                "calories": round(targets["daily_calories"] * 0.35),
                "protein_g": round(targets["protein_g"] * 0.32),
                "carbs_g": round(targets["carbs_g"] * 0.36),
                "fats_g": round(targets["fats_g"] * 0.30),
                "ingredients": ["2-3 whole wheat Phulkas", "1 bowl Gobi Matar Shaak", "1 katori Gujarati Tuvar Dal", "1/2 cup steamed rice", "Kachumber salad"]
            }
            snack_2 = {
                "meal": "Evening Snack",
                "time": "05:00 PM",
                "name": "Mixed Vegetable Handvo (2 Squares) & Green Tea",
                "dish": "Steamed/Baked Handvo",
                "description": "Traditional Gujarati baked savory cake made of fermented lentils and grated bottle gourd (lauki).",
                "calories": round(targets["daily_calories"] * 0.10),
                "protein_g": round(targets["protein_g"] * 0.12),
                "carbs_g": round(targets["carbs_g"] * 0.10),
                "fats_g": round(targets["fats_g"] * 0.10),
                "ingredients": ["2 medium squares baked Handvo", "Green chutney & 1 cup green tea"]
            }
            dinner = {
                "meal": "Dinner",
                "time": "07:45 PM",
                "name": "Light Vegetable Pulao with Spiced Boondi/Cucumber Raita",
                "dish": "Veg Pulao & Raita",
                "description": "Fragrant rice with french beans, carrots, and green peas accompanied by cooling curd raita.",
                "calories": round(targets["daily_calories"] * 0.20),
                "protein_g": round(targets["protein_g"] * 0.18),
                "carbs_g": round(targets["carbs_g"] * 0.22),
                "fats_g": round(targets["fats_g"] * 0.18),
                "ingredients": ["1 bowl light Vegetable Pulao", "1 katori Cucumber-Mint Raita", "Roasted papad"]
            }
            bedtime = {
                "meal": "Bedtime Drink",
                "time": "09:45 PM",
                "name": "Warm Saunf & Green Elaichi Infusion",
                "dish": "Fennel Tea",
                "description": "Aids overnight digestive comfort.",
                "calories": 10,
                "protein_g": 0,
                "carbs_g": 2,
                "fats_g": 0,
                "ingredients": ["1 cup warm fennel seed tea"]
            }

        # -------------------------------------------------------------
        # DAY 7: Idli Sambar -> Sev Tameta Nu Shaak & Roti -> Sprouts -> Paneer Khichdi
        # -------------------------------------------------------------
        else:
            breakfast = {
                "meal": "Breakfast",
                "time": "08:00 AM",
                "name": "Steamed Idli (3 pcs) with Vegetable Sambar & Coconut Chutney",
                "dish": "Idli Sambar",
                "description": "Steamed fermented rice-urad dal cakes with piping hot vegetable sambar packed with drumstick and tomatoes.",
                "calories": round(targets["daily_calories"] * 0.26),
                "protein_g": round(targets["protein_g"] * 0.26),
                "carbs_g": round(targets["carbs_g"] * 0.28),
                "fats_g": round(targets["fats_g"] * 0.18),
                "ingredients": ["3 steamed Idlis", "1 large bowl mixed vegetable Sambar (with drumstick, pumpkin, tomato)", "2 tbsp fresh coconut-coriander chutney"]
            }
            snack_1 = {
                "meal": "Mid-Morning",
                "time": "11:00 AM",
                "name": "Fresh Banana or Papaya Bowl with Soaked Almonds",
                "dish": "Banana / Papaya & Nuts",
                "description": "High potassium and sustained electrolyte energy.",
                "calories": round(targets["daily_calories"] * 0.08),
                "protein_g": round(targets["protein_g"] * 0.05),
                "carbs_g": round(targets["carbs_g"] * 0.12),
                "fats_g": round(targets["fats_g"] * 0.08),
                "ingredients": ["1 ripe medium banana or 1 bowl diced papaya", "5 soaked almonds"]
            }
            lunch = {
                "meal": "Lunch",
                "time": "01:30 PM",
                "name": "Phulka with Kathiyawadi Sev Tameta Nu Shaak, Moong Dal & Rice",
                "dish": "Sev Tameta Roti Thali",
                "description": "Flavorful, tangy tomato curry with chickpea sev, paired with wholesome phulkas and yellow dal.",
                "calories": round(targets["daily_calories"] * 0.35),
                "protein_g": round(targets["protein_g"] * 0.32),
                "carbs_g": round(targets["carbs_g"] * 0.36),
                "fats_g": round(targets["fats_g"] * 0.30),
                "ingredients": ["2-3 soft Phulkas", "1 bowl Sev Tameta Nu Shaak (tomatoes + crisp chickpea sev)", "1 katori Moong Dal Tadka", "1/2 cup steamed rice", "Fresh onion cucumber salad"]
            }
            snack_2 = {
                "meal": "Evening Snack",
                "time": "05:00 PM",
                "name": "Boiled Moong Sprouts Chaat & Ginger Green Tea",
                "dish": "Sprouts Chaat",
                "description": "Crunchy high-protein sprouts tossed with cumin and lemon juice.",
                "calories": round(targets["daily_calories"] * 0.09),
                "protein_g": round(targets["protein_g"] * 0.12),
                "carbs_g": round(targets["carbs_g"] * 0.08),
                "fats_g": round(targets["fats_g"] * 0.08),
                "ingredients": ["1 small bowl boiled moong sprouts", "Fresh lemon juice, tomato & rock salt", "1 cup ginger green tea"]
            }
            dinner = {
                "meal": "Dinner",
                "time": "07:45 PM",
                "name": "Paneer Moong Dal Khichdi with Roasted Papad & Cucumber",
                "dish": "Paneer Khichdi",
                "description": "Comforting khichdi enriched with soft paneer cubes for higher protein satiety.",
                "calories": round(targets["daily_calories"] * 0.20),
                "protein_g": round(targets["protein_g"] * 0.22),
                "carbs_g": round(targets["carbs_g"] * 0.20),
                "fats_g": round(targets["fats_g"] * 0.20),
                "ingredients": ["1 bowl Moong Dal Khichdi with 50g paneer cubes", "Roasted papad", "Fresh cucumber slices"]
            }
            bedtime = {
                "meal": "Bedtime Recovery",
                "time": "09:45 PM",
                "name": "Golden Haldi Doodh",
                "dish": "Turmeric Milk",
                "description": "Warm Ayurvedic relaxation tonic.",
                "calories": 25,
                "protein_g": 1,
                "carbs_g": 3,
                "fats_g": 1,
                "ingredients": ["1 cup warm milk with haldi & black pepper"]
            }

        return [breakfast, snack_1, lunch, snack_2, dinner, bedtime]

    def _build_guidelines(self, condition, goal, cuisine, diet_str):
        """Constructs culturally grounded, non-exotic dietary guidelines."""
        c_lower = condition.lower()

        superfoods = [
            "Yellow Moong Dal & Sprouted Lentils (Light, high-protein, zero bloat)",
            "Methi (Fenugreek) & Palak (Spinach) (Regulates insulin & rich in iron)",
            "Chaas (Spiced Buttermilk) with roasted Jeera (Natural daily probiotic)",
            "Roasted Kala Chana & Makhana (Slow-burning low-glycemic crunch)",
            "Haldi (Turmeric) with Black Pepper & Cumin (Potent cellular anti-inflammatory)"
        ]

        if "diabetes" in c_lower or "sugar" in c_lower:
            superfoods.insert(0, "Karela (Bitter Gourd) & Jamun Seed Powder (Charantin for blood sugar control)")
            superfoods.insert(1, "Methi Dana (Fenugreek water) first thing in the morning")
        elif "bp" in c_lower or "hypertension" in c_lower:
            superfoods.insert(0, "Fresh Beetroot & Cucumber salad (Nitrates & potassium to dilate arteries)")
            superfoods.insert(1, "Garlic (Lasun) in tadka for vascular flexibility")
        elif "pcos" in c_lower or "thyroid" in c_lower:
            superfoods.insert(0, "Spearmint Tea & Soaked Flaxseeds (Alsi) for hormonal clearance")

        foods_to_avoid = [
            "Deep-fried Farsan (Fafda, Gathiya, Sev, Fried Puris, Samosas)",
            "Refined Maida items (Bakery biscuits, white bread, instant noodles)",
            "Excess added refined sugar in daily Dal/Kadhi (use natural spices, lemon, or minimal jaggery)",
            "Sugary sodas, packaged fruit juices & sweetened tea/chai overconsumption (>2 cups/day)",
            "Reused vegetable cooking oils (dalda, trans-fats, hydrogenated fats)"
        ]

        timing_rules = [
            "Drink 1 glass of lukewarm water (with lemon or jeera) immediately upon waking up.",
            "Eat a fiber-rich salad (Kachumber) or vegetable FIRST, followed by Roti/Dal/Sabzi.",
            "Keep dinner light (e.g. Khichdi / Dalia / Vegetable Upma) and finish by 8:00 PM.",
            "Enjoy a 15-minute gentle stroll (Shatapawali) after dinner to assist glucose clearance."
        ]

        return {
            "condition_focus": f"Nutrition Strategy for {condition.title()}",
            "goal_focus": f"Calibrated for {goal}",
            "cuisine_focus": f"{cuisine.replace('_', ' ').title()} Cuisine Friendly",
            "dietary_style": diet_str,
            "superfoods": superfoods,
            "foods_to_avoid": foods_to_avoid,
            "nutrient_timing_rules": timing_rules
        }

    def _generate_gemini_diet_plan(self, user_stats, targets, custom_notes, cuisine, day_number=1):
        """Attempt generating with Gemini API if key is present, prompting for culturally authentic Indian meals."""
        try:
            prompt = f"""
            You are an expert Indian Clinical Dietitian and Nutritionist specializing in Gujarati, Western, and Regional Indian cuisines.
            Generate a personalized 1-day structured diet plan in valid JSON format using authentic, affordable Indian home foods.
            
            IMPORTANT CULTURAL RULES:
            - Prioritize everyday Indian household foods (Poha, Methi Thepla, Moong Dal Chilla, Roti, Gujarati Dal, Sabzi, Rice, Khichdi, Kadhi, Chaas, Roasted Chana, Makhana, Paneer, Upma, Sprouts).
            - Do NOT recommend exotic Western foods (quinoa, avocado, kale, chia seeds, blueberries, asparagus) unless explicitly requested in notes.
            - Ensure exact macronutrient and calorie accuracy matching the target numbers below.
            
            User Profile:
            - Age: {user_stats.get('age')}
            - Gender: {user_stats.get('gender')}
            - Height: {user_stats.get('height_cm')} cm
            - Weight: {user_stats.get('weight_kg')} kg
            - Activity Level: {user_stats.get('activity_level')}
            - Health Condition: {user_stats.get('condition') or user_stats.get('disease_condition')}
            - Goal: {user_stats.get('goal')}
            - Cuisine Preference: {cuisine}
            - Dietary Preferences: {user_stats.get('dietary_preferences')}
            - User's Custom Notes: {custom_notes}
            - Day: {day_number}
            
            Targets:
            - Calories: {targets['daily_calories']} kcal
            - Protein: {targets['protein_g']} g
            - Carbs: {targets['carbs_g']} g
            - Fats: {targets['fats_g']} g
            - Water: {targets['water_liters']} L ({targets['water_glasses']} glasses)
            
            Output MUST be valid JSON strictly matching this structure:
            {{
                "title": "Custom {user_stats.get('condition', 'Health').title()} Protocol ({cuisine.title()})",
                "condition": "{user_stats.get('condition', 'General Health')}",
                "goal": "{user_stats.get('goal', 'Healthy Living')}",
                "dietary_preference": "{cuisine.title()} Home Diet",
                "cuisine": "{cuisine.title()}",
                "day_number": {day_number},
                "targets": {{
                    "daily_calories": {targets['daily_calories']},
                    "protein_g": {targets['protein_g']},
                    "carbs_g": {targets['carbs_g']},
                    "fats_g": {targets['fats_g']},
                    "water_liters": {targets['water_liters']},
                    "water_glasses": {targets['water_glasses']}
                }},
                "meals": [
                    {{
                        "meal": "Breakfast",
                        "time": "08:00 AM",
                        "name": "...",
                        "dish": "...",
                        "description": "...",
                        "calories": {round(targets['daily_calories']*0.25)},
                        "protein_g": {round(targets['protein_g']*0.25)},
                        "carbs_g": {round(targets['carbs_g']*0.28)},
                        "fats_g": {round(targets['fats_g']*0.20)},
                        "ingredients": ["...", "..."]
                    }}
                    // 6 meals: Breakfast, Mid-Morning, Lunch, Evening Snack, Dinner, Bedtime Recovery
                ],
                "clinical_guidelines": {{
                    "condition_focus": "...",
                    "goal_focus": "...",
                    "cuisine_focus": "...",
                    "dietary_style": "...",
                    "superfoods": ["...", "..."],
                    "foods_to_avoid": ["...", "..."],
                    "nutrient_timing_rules": ["...", "..."]
                }},
                "summary": "..."
            }}
            """
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={self.api_key}"
            payload = {
                "contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {"response_mime_type": "application/json"}
            }
            req = urllib.request.Request(
                url,
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json"}
            )
            with urllib.request.urlopen(req, timeout=10) as response:
                res_data = json.loads(response.read().decode("utf-8"))
                text = res_data["candidates"][0]["content"]["parts"][0]["text"]
                return json.loads(text)
        except Exception:
            return None

    # -------------------------------------------------------------
    # NATURAL LANGUAGE FOOD, RECIPE & INTENT INTELLIGENCE ENGINE
    # -------------------------------------------------------------
    def get_recipe_database(self):
        """
        Comprehensive database of healthy Indian and global homestyle recipes
        with base quantities, prep/cook times, steps, and approximate nutrition.
        """
        core_recipes = {
            "khichdi": {
                "name": "Nutritious Moong Dal Vegetable Khichdi",
                "dish_key": "khichdi",
                "prep_time": "10 mins",
                "cook_time": "15 mins",
                "base_servings": 2,
                "base_ingredients": [
                    {"qty": 0.5, "unit": "cup", "item": "split yellow moong dal (washed)"},
                    {"qty": 0.5, "unit": "cup", "item": "rice (or broken wheat / brown rice)"},
                    {"qty": 0.5, "unit": "cup", "item": "chopped mixed vegetables (carrots, beans, green peas)"},
                    {"qty": 1.0, "unit": "tsp", "item": "cumin seeds (Jeera)"},
                    {"qty": 0.25, "unit": "tsp", "item": "turmeric powder (Haldi)"},
                    {"qty": 1.0, "unit": "pinch", "item": "asafoetida (Hing)"},
                    {"qty": 1.0, "unit": "tsp", "item": "pure cow ghee or cold-pressed oil"},
                    {"qty": 3.5, "unit": "cups", "item": "water"},
                    {"qty": 1.0, "unit": "tsp", "item": "rock salt (to taste)"}
                ],
                "prep_instructions": "Wash split yellow moong dal and rice together in water until water runs clear. Drain and set aside.",
                "steps": [
                    "Heat 1 tsp ghee or oil in a pressure cooker. Add cumin seeds (jeera) and a pinch of hing. Let them splutter.",
                    "Add chopped carrots, green peas, and beans. Sauté gently on medium heat for 1 minute.",
                    "Add the washed dal and rice, turmeric powder, and salt. Stir gently for 30 seconds so the grains coat with the spices.",
                    "Pour 3.5 cups of water and pressure cook for 3-4 whistles on medium flame.",
                    "Allow pressure to release naturally. Stir gently to achieve a soft, porridge-like consistency.",
                    "Serve hot with fresh homemade curd, Gujarati kadhi, and a fresh kachumber salad."
                ],
                "nutrition_per_serving": {"calories": 380, "protein_g": 16, "carbs_g": 58, "fats_g": 8, "fiber_g": 6},
                "dietitian_tip": "Using a 1:1 ratio of yellow moong dal to rice doubles the protein and fiber content compared to traditional restaurant khichdi."
            },
            "thepla": {
                "name": "Soft Low-Oil Methi Thepla",
                "dish_key": "thepla",
                "prep_time": "15 mins",
                "cook_time": "10 mins",
                "base_servings": 2,
                "base_ingredients": [
                    {"qty": 1.0, "unit": "cup", "item": "whole wheat flour"},
                    {"qty": 2.0, "unit": "tbsp", "item": "besan (gram flour, for extra protein)"},
                    {"qty": 1.0, "unit": "cup", "item": "fresh methi (fenugreek) leaves, finely chopped"},
                    {"qty": 2.0, "unit": "tbsp", "item": "fresh homemade curd (Dahi)"},
                    {"qty": 0.5, "unit": "tsp", "item": "ajwain (carom seeds) & sesame seeds (Til)"},
                    {"qty": 0.5, "unit": "tsp", "item": "turmeric and mild red chilli powder"},
                    {"qty": 1.0, "unit": "tsp", "item": "cold-pressed oil for kneading and tawa"},
                    {"qty": 1.0, "unit": "tsp", "item": "rock salt"}
                ],
                "prep_instructions": "Wash and finely chop fresh fenugreek (methi) leaves. In a mixing bowl, combine all flours, spices, chopped methi, and curd.",
                "steps": [
                    "Knead into a soft, pliable dough using curd and 2-3 tablespoons of warm water. Rest for 10 minutes.",
                    "Divide into small equal-sized dough balls and roll thin into flat circles using a rolling pin.",
                    "Heat a flat tawa on medium flame. Place the thepla and cook until light brown spots appear.",
                    "Flip and apply a few drops of oil on both sides. Press gently with a spatula until cooked through.",
                    "Serve warm with low-fat curd and green mint-coriander chutney."
                ],
                "nutrition_per_serving": {"calories": 290, "protein_g": 10, "carbs_g": 42, "fats_g": 7, "fiber_g": 5},
                "dietitian_tip": "Kneading the dough with fresh curd ensures the theplas stay remarkably soft for hours without requiring excess oil or butter."
            },
            "poha": {
                "name": "High-Fiber Vegetable Poha with Roasted Peanuts",
                "dish_key": "poha",
                "prep_time": "10 mins",
                "cook_time": "10 mins",
                "base_servings": 2,
                "base_ingredients": [
                    {"qty": 1.5, "unit": "cups", "item": "thick poha (flattened rice)"},
                    {"qty": 2.0, "unit": "tbsp", "item": "raw peanuts"},
                    {"qty": 0.5, "unit": "cup", "item": "diced onions, carrots, and green peas"},
                    {"qty": 1.0, "unit": "pc", "item": "green chilli & 8 fresh curry leaves"},
                    {"qty": 0.5, "unit": "tsp", "item": "mustard seeds (Rai) & turmeric powder"},
                    {"qty": 1.0, "unit": "tsp", "item": "cold-pressed groundnut oil"},
                    {"qty": 0.5, "unit": "pc", "item": "fresh lemon juice & chopped coriander"}
                ],
                "prep_instructions": "Rinse poha gently in a colander under running water for 30 seconds. Drain completely and let it soften for 5 minutes.",
                "steps": [
                    "Heat 1 tsp oil in a pan. Add peanuts and roast on low flame until crunchy. Remove and set aside.",
                    "In the same pan, add mustard seeds, curry leaves, and green chillies to splutter.",
                    "Add chopped onions and vegetables. Sauté for 3-4 minutes until tender-crisp.",
                    "Add turmeric and salt. Gently toss in the softened poha and roasted peanuts.",
                    "Cover with a lid on low flame for 2 minutes. Turn off heat, squeeze fresh lemon juice, garnish with coriander and serve hot."
                ],
                "nutrition_per_serving": {"calories": 320, "protein_g": 9, "carbs_g": 48, "fats_g": 10, "fiber_g": 4},
                "dietitian_tip": "Peanuts supply essential healthy fats and plant protein, transforming simple flattened rice into a slow-digesting, balanced breakfast."
            },
            "chilla": {
                "name": "Crispy Moong Dal / Besan Chilla with Grated Paneer",
                "dish_key": "chilla",
                "prep_time": "10 mins",
                "cook_time": "10 mins",
                "base_servings": 2,
                "base_ingredients": [
                    {"qty": 1.0, "unit": "cup", "item": "yellow moong dal (soaked 2 hrs & ground) OR 1 cup Besan"},
                    {"qty": 60.0, "unit": "g", "item": "fresh grated paneer (or tofu for vegan)"},
                    {"qty": 0.25, "unit": "cup", "item": "finely chopped onions, tomatoes, and fresh coriander"},
                    {"qty": 0.5, "unit": "tsp", "item": "ajwain (carom seeds) & grated ginger"},
                    {"qty": 1.0, "unit": "pinch", "item": "asafoetida (Hing) & rock salt"},
                    {"qty": 1.0, "unit": "tsp", "item": "oil for tawa"}
                ],
                "prep_instructions": "Whisk ground moong dal or besan with water, ginger, ajwain, salt, and hing into a smooth pouring batter.",
                "steps": [
                    "Heat a non-stick or cast-iron tawa. Pour a ladle of batter and spread into a thin round circle.",
                    "Drizzle 2-3 drops of oil along the edges and cook on medium flame until golden crisp.",
                    "Flip and cook the second side for 1 minute.",
                    "Spread grated paneer and chopped coriander in the center, fold over, and serve hot with mint chutney."
                ],
                "nutrition_per_serving": {"calories": 340, "protein_g": 22, "carbs_g": 34, "fats_g": 12, "fiber_g": 6},
                "dietitian_tip": "Moong dal chilla is one of the highest protein-to-calorie vegetarian breakfasts in Indian cuisine, keeping you full for 4-5 hours."
            },
            "pulao": {
                "name": "High-Protein Paneer Vegetable Pulao",
                "dish_key": "pulao",
                "prep_time": "15 mins",
                "cook_time": "15 mins",
                "base_servings": 2,
                "base_ingredients": [
                    {"qty": 1.0, "unit": "cup", "item": "Basmati rice (soaked for 20 mins)"},
                    {"qty": 100.0, "unit": "g", "item": "fresh paneer cubes (lightly pan-toasted)"},
                    {"qty": 0.5, "unit": "cup", "item": "green peas, diced carrots, and french beans"},
                    {"qty": 1.0, "unit": "tsp", "item": "cumin seeds, 1 bay leaf, 2 green cardamoms, 1 inch cinnamon"},
                    {"qty": 1.0, "unit": "tsp", "item": "pure cow ghee or oil"},
                    {"qty": 2.0, "unit": "cups", "item": "water & salt to taste"}
                ],
                "prep_instructions": "Rinse Basmati rice and soak in water for 20 minutes. Dice vegetables and cube fresh paneer.",
                "steps": [
                    "Heat 1 tsp ghee/oil in a heavy pot. Add whole spices (cumin, bay leaf, cardamom, cinnamon) until fragrant.",
                    "Add sliced onions and mixed vegetables. Sauté for 2-3 minutes.",
                    "Add soaked, drained rice and stir gently for 1 minute so the grains are lightly coated.",
                    "Pour 2 cups of water, add salt, and arrange paneer cubes gently on top.",
                    "Cover with a tight lid and simmer on low heat for 12-14 minutes until rice is fluffy and water is fully absorbed.",
                    "Let it rest covered for 5 minutes, fluff gently with a fork, and serve with cucumber-mint raita."
                ],
                "nutrition_per_serving": {"calories": 460, "protein_g": 24, "carbs_g": 52, "fats_g": 16, "fiber_g": 5},
                "dietitian_tip": "Pairing paneer with rice creates a complete amino acid profile while blunting post-meal blood sugar response."
            },
            "kadhi": {
                "name": "Gut-Soothing Gujarati Kadhi",
                "dish_key": "kadhi",
                "prep_time": "5 mins",
                "cook_time": "12 mins",
                "base_servings": 2,
                "base_ingredients": [
                    {"qty": 1.0, "unit": "cup", "item": "fresh homemade curd (Dahi, whisked with 2 cups water)"},
                    {"qty": 2.0, "unit": "tbsp", "item": "besan (gram flour)"},
                    {"qty": 1.0, "unit": "tsp", "item": "grated ginger & 1 crushed green chilli"},
                    {"qty": 0.5, "unit": "tsp", "item": "mustard seeds, cumin seeds, and fenugreek seeds (Methi)"},
                    {"qty": 8.0, "unit": "pcs", "item": "fresh curry leaves & pinch of hing"},
                    {"qty": 1.0, "unit": "tsp", "item": "pure cow ghee for tempering"}
                ],
                "prep_instructions": "In a bowl, whisk curd, water, besan, grated ginger, green chilli, and rock salt until completely smooth without lumps.",
                "steps": [
                    "Pour the buttermilk mixture into a pan and bring to a gentle boil on medium heat, stirring continuously to prevent separation.",
                    "In a small tadka pan, heat 1 tsp ghee. Add mustard seeds, cumin seeds, methi seeds, hing, and curry leaves until fragrant.",
                    "Pour the sizzling tadka immediately into the boiling kadhi.",
                    "Simmer on low flame for 5 minutes. Garnish with fresh coriander and serve hot alongside khichdi."
                ],
                "nutrition_per_serving": {"calories": 140, "protein_g": 6, "carbs_g": 12, "fats_g": 6, "fiber_g": 1},
                "dietitian_tip": "Tempering kadhi with fenugreek (methi) seeds and hing stimulates digestive enzymes and soothes acidity."
            },
            "dal_rice": {
                "name": "Comforting Yellow Moong Dal with Steamed Rice",
                "dish_key": "dal_rice",
                "prep_time": "10 mins",
                "cook_time": "15 mins",
                "base_servings": 2,
                "base_ingredients": [
                    {"qty": 0.75, "unit": "cup", "item": "yellow moong dal (or tuvar dal)"},
                    {"qty": 0.75, "unit": "cup", "item": "steamed rice"},
                    {"qty": 1.0, "unit": "medium", "item": "tomato, chopped"},
                    {"qty": 1.0, "unit": "tsp", "item": "cumin seeds (Jeera) & pinch of Hing"},
                    {"qty": 0.5, "unit": "tsp", "item": "turmeric powder & grated ginger"},
                    {"qty": 1.0, "unit": "tsp", "item": "ghee or cold-pressed oil"}
                ],
                "prep_instructions": "Wash dal thoroughly. Pressure cook with 2.5 cups water, turmeric, ginger, and salt for 3 whistles.",
                "steps": [
                    "Whisk cooked dal lightly for smooth consistency.",
                    "Heat 1 tsp ghee/oil in a pan, add cumin seeds, hing, and chopped tomatoes. Sauté until soft.",
                    "Pour tomato tadka into the dal and simmer for 3 minutes.",
                    "Serve steaming hot over a bed of warm rice with a side of fresh cucumber-onion salad."
                ],
                "nutrition_per_serving": {"calories": 390, "protein_g": 16, "carbs_g": 64, "fats_g": 7, "fiber_g": 6},
                "dietitian_tip": "Yellow moong dal is the easiest legume to digest and provides an ideal protein balance when paired with rice."
            },
            "rajma_rice": {
                "name": "High-Fiber Punjabi Rajma with Steamed Jeera Rice",
                "dish_key": "rajma_rice",
                "prep_time": "15 mins (plus soaking)",
                "cook_time": "25 mins",
                "base_servings": 2,
                "base_ingredients": [
                    {"qty": 0.75, "unit": "cup", "item": "red kidney beans (Rajma, soaked overnight)"},
                    {"qty": 0.75, "unit": "cup", "item": "steamed Basmati or brown rice"},
                    {"qty": 2.0, "unit": "medium", "item": "pureed tomatoes, onions, ginger, and garlic"},
                    {"qty": 1.0, "unit": "tsp", "item": "cumin seeds, coriander powder, garam masala"},
                    {"qty": 1.0, "unit": "tsp", "item": "mustard oil or ghee"}
                ],
                "prep_instructions": "Soak rajma overnight in water. Pressure cook for 5-6 whistles until soft and melt-in-the-mouth.",
                "steps": [
                    "Heat oil in a pan, add cumin seeds, onion-tomato masala paste, and spices. Cook until aromatic.",
                    "Add boiled rajma along with its cooking broth. Mash a few beans with the back of a spoon to thicken the gravy.",
                    "Simmer on medium heat for 10 minutes until rich and thick.",
                    "Serve with steamed jeera rice and sliced onions with lemon."
                ],
                "nutrition_per_serving": {"calories": 440, "protein_g": 18, "carbs_g": 70, "fats_g": 8, "fiber_g": 10},
                "dietitian_tip": "Rajma is loaded with soluble fiber that slows digestion, promotes satiety, and improves cholesterol levels."
            },
            "chole": {
                "name": "Spiced Amritsari Chole with Whole Wheat Phulkas",
                "dish_key": "chole",
                "prep_time": "15 mins (plus soaking)",
                "cook_time": "20 mins",
                "base_servings": 2,
                "base_ingredients": [
                    {"qty": 0.75, "unit": "cup", "item": "white chickpeas (Kabuli Chana, soaked overnight)"},
                    {"qty": 4.0, "unit": "pcs", "item": "whole wheat Phulkas or 1 cup steamed rice"},
                    {"qty": 2.0, "unit": "medium", "item": "tomatoes pureed with ginger and green chillies"},
                    {"qty": 1.0, "unit": "tsp", "item": "chole masala, cumin seeds, amchur (dry mango powder)"},
                    {"qty": 1.0, "unit": "tsp", "item": "cold-pressed oil"}
                ],
                "prep_instructions": "Soak chickpeas overnight. Pressure cook with a pinch of salt and a tea bag (for authentic dark color) for 5 whistles.",
                "steps": [
                    "Heat oil in a pan. Add cumin seeds and tomato-ginger puree. Cook until oil separates.",
                    "Add chole masala, amchur powder, and boiled chickpeas with half the cooking water.",
                    "Simmer for 10 minutes on medium heat, lightly mashing some chickpeas for a rich gravy.",
                    "Garnish with julienned ginger, fresh coriander, and serve with hot phulkas."
                ],
                "nutrition_per_serving": {"calories": 420, "protein_g": 17, "carbs_g": 66, "fats_g": 9, "fiber_g": 11},
                "dietitian_tip": "Chickpeas have one of the lowest glycemic indexes among all whole carbohydrates, supporting sustained all-day energy."
            },
            "upma": {
                "name": "Vegetable Semolina / Rava Upma with Peanuts",
                "dish_key": "upma",
                "prep_time": "10 mins",
                "cook_time": "10 mins",
                "base_servings": 2,
                "base_ingredients": [
                    {"qty": 1.0, "unit": "cup", "item": "roasted semolina (Rava / Sooji)"},
                    {"qty": 2.0, "unit": "tbsp", "item": "peanuts & 1 tsp chana dal"},
                    {"qty": 0.5, "unit": "cup", "item": "mixed vegetables (carrots, green peas, onions)"},
                    {"qty": 1.0, "unit": "pc", "item": "green chilli, ginger, curry leaves"},
                    {"qty": 0.5, "unit": "tsp", "item": "mustard seeds & 1 tsp oil"},
                    {"qty": 2.5, "unit": "cups", "item": "boiling water & salt"}
                ],
                "prep_instructions": "Dry roast semolina on medium flame for 3-4 minutes until fragrant. Set aside.",
                "steps": [
                    "Heat oil in a pan. Add mustard seeds, chana dal, peanuts, curry leaves, and green chillies to splutter.",
                    "Add chopped onions and vegetables. Sauté for 3 minutes.",
                    "Pour 2.5 cups of boiling water and add salt.",
                    "Slowly pour roasted rava while stirring continuously with a whisk to prevent lumps.",
                    "Cover on low heat for 2 minutes until water is absorbed and upma is fluffy.",
                    "Finish with fresh lemon juice and coriander."
                ],
                "nutrition_per_serving": {"calories": 310, "protein_g": 8, "carbs_g": 46, "fats_g": 9, "fiber_g": 4},
                "dietitian_tip": "Adding extra carrots, peas, and peanuts lowers the glycemic load of semolina while boosting micronutrients."
            },
            "idli": {
                "name": "Steamed Idlis with High-Fiber Vegetable Sambar",
                "dish_key": "idli",
                "prep_time": "10 mins",
                "cook_time": "15 mins",
                "base_servings": 2,
                "base_ingredients": [
                    {"qty": 6.0, "unit": "pcs", "item": "steamed rice-urad dal Idlis (fermented)"},
                    {"qty": 1.5, "unit": "cups", "item": "vegetable Sambar (tuvar dal with drumstick, pumpkin, tomato)"},
                    {"qty": 2.0, "unit": "tbsp", "item": "fresh coconut-coriander chutney"}
                ],
                "prep_instructions": "Steam fermented idli batter in an idli cooker for 10-12 minutes until soft and spongy.",
                "steps": [
                    "Cook tuvar dal with drumsticks, pumpkin, tomatoes, turmeric, and sambar powder.",
                    "Temper sambar with mustard seeds, curry leaves, and dried red chillies.",
                    "Serve 3 hot steamed idlis submerged in a large bowl of vegetable sambar with coconut chutney on the side."
                ],
                "nutrition_per_serving": {"calories": 320, "protein_g": 12, "carbs_g": 54, "fats_g": 4, "fiber_g": 7},
                "dietitian_tip": "Fermentation increases the bioavailability of Vitamin B12 and essential minerals while keeping idlis virtually fat-free."
            },
            "paneer": {
                "name": "High-Protein Paneer Bhurji / Palak Paneer with Phulkas",
                "dish_key": "paneer",
                "prep_time": "10 mins",
                "cook_time": "12 mins",
                "base_servings": 2,
                "base_ingredients": [
                    {"qty": 150.0, "unit": "g", "item": "fresh crumbled or cubed paneer (low-fat or dairy)"},
                    {"qty": 4.0, "unit": "pcs", "item": "soft whole wheat Phulkas"},
                    {"qty": 1.0, "unit": "medium", "item": "onion & tomato, finely diced"},
                    {"qty": 1.0, "unit": "cup", "item": "fresh spinach puree (for palak paneer) or capsicum"},
                    {"qty": 1.0, "unit": "tsp", "item": "cumin, turmeric, kasuri methi, and garam masala"},
                    {"qty": 1.0, "unit": "tsp", "item": "cold-pressed oil"}
                ],
                "prep_instructions": "Crumble or cube fresh paneer. Dice onions, tomatoes, and green chillies.",
                "steps": [
                    "Heat 1 tsp oil in a pan. Add cumin seeds, onions, ginger, and green chillies. Sauté until golden.",
                    "Add tomatoes and spices. Cook for 2-3 minutes until soft.",
                    "Add crumbled paneer (or spinach puree + cubed paneer). Toss gently on medium heat for 3-4 minutes.",
                    "Garnish with crushed Kasuri Methi and fresh coriander. Serve with warm phulkas."
                ],
                "nutrition_per_serving": {"calories": 380, "protein_g": 24, "carbs_g": 38, "fats_g": 15, "fiber_g": 5},
                "dietitian_tip": "Paneer is rich in casein protein, which digests slowly and provides steady amino acid delivery to muscles."
            },
            "oats": {
                "name": "Vegetable Masala Oats Power Bowl",
                "dish_key": "oats",
                "prep_time": "5 mins",
                "cook_time": "8 mins",
                "base_servings": 2,
                "base_ingredients": [
                    {"qty": 1.0, "unit": "cup", "item": "rolled oats or whole grain oats"},
                    {"qty": 0.5, "unit": "cup", "item": "finely chopped carrots, green peas, capsicum"},
                    {"qty": 1.0, "unit": "tsp", "item": "cumin seeds, turmeric, and chaat masala"},
                    {"qty": 1.0, "unit": "tsp", "item": "cold-pressed oil"},
                    {"qty": 2.5, "unit": "cups", "item": "water & rock salt"}
                ],
                "prep_instructions": "Chop vegetables finely. Measure rolled oats.",
                "steps": [
                    "Heat 1 tsp oil in a pan. Add cumin seeds and chopped vegetables. Sauté for 2 minutes.",
                    "Add turmeric powder, salt, and 2.5 cups of water. Bring to a boil.",
                    "Stir in the rolled oats and simmer on medium flame for 4-5 minutes until creamy.",
                    "Turn off heat, stir in fresh lemon juice and coriander, and serve hot."
                ],
                "nutrition_per_serving": {"calories": 280, "protein_g": 11, "carbs_g": 42, "fats_g": 6, "fiber_g": 7},
                "dietitian_tip": "Oats contain beta-glucan soluble fiber that binds to cholesterol and promotes balanced blood glucose levels."
            },
            "pasta": {
                "name": "Whole Wheat Vegetable Pasta in Fresh Tomato Herb Sauce",
                "dish_key": "pasta",
                "prep_time": "10 mins",
                "cook_time": "12 mins",
                "base_servings": 2,
                "base_ingredients": [
                    {"qty": 1.5, "unit": "cups", "item": "whole wheat or semolina pasta"},
                    {"qty": 1.0, "unit": "cup", "item": "broccoli florets, carrots, and bell peppers"},
                    {"qty": 2.0, "unit": "medium", "item": "fresh ripe tomatoes, pureed"},
                    {"qty": 2.0, "unit": "cloves", "item": "garlic, minced"},
                    {"qty": 1.0, "unit": "tsp", "item": "extra virgin olive oil"},
                    {"qty": 1.0, "unit": "tsp", "item": "dried oregano, basil, and red pepper flakes"}
                ],
                "prep_instructions": "Boil pasta in salted water until al dente (approx 8-9 mins). Drain and reserve 1/4 cup pasta water.",
                "steps": [
                    "Heat 1 tsp olive oil in a pan. Add minced garlic and sauté for 30 seconds until fragrant.",
                    "Add chopped vegetables and stir-fry for 2-3 minutes.",
                    "Pour in fresh tomato puree, oregano, basil, salt, and black pepper. Simmer for 5 minutes.",
                    "Toss boiled pasta into the sauce, add 2 tbsp reserved pasta water for silkiness, and cook together for 1 minute.",
                    "Serve warm with a sprinkle of fresh herbs."
                ],
                "nutrition_per_serving": {"calories": 390, "protein_g": 16, "carbs_g": 62, "fats_g": 8, "fiber_g": 8},
                "dietitian_tip": "Whole wheat pasta with generous vegetables cuts glycemic impact in half compared to refined white flour pasta."
            },
            "aloo_rice": {
                "name": "Fragrant Homestyle Aloo Matar Pulao / Tehri",
                "dish_key": "aloo_rice",
                "prep_time": "10 mins",
                "cook_time": "15 mins",
                "base_servings": 2,
                "base_ingredients": [
                    {"qty": 1.0, "unit": "cup", "item": "rice (soaked 15 mins)"},
                    {"qty": 1.0, "unit": "medium", "item": "potato (Aloo), peeled & cubed"},
                    {"qty": 0.5, "unit": "cup", "item": "green peas (Matar)"},
                    {"qty": 1.0, "unit": "tsp", "item": "cumin seeds, bay leaf, turmeric, garam masala"},
                    {"qty": 1.0, "unit": "tsp", "item": "oil or ghee"},
                    {"qty": 2.0, "unit": "cups", "item": "water & salt"}
                ],
                "prep_instructions": "Peel and cube potatoes. Rinse and soak rice for 15 minutes.",
                "steps": [
                    "Heat 1 tsp oil/ghee in a cooker or pot. Add cumin seeds and bay leaf.",
                    "Add cubed potatoes and green peas. Sauté for 2 minutes.",
                    "Add turmeric, garam masala, salt, and drained rice.",
                    "Add 2 cups water, close cooker lid, and cook for 2 whistles (or simmer covered for 12 mins).",
                    "Rest for 5 mins, fluff with fork, and serve with fresh mint curd raita."
                ],
                "nutrition_per_serving": {"calories": 380, "protein_g": 9, "carbs_g": 68, "fats_g": 7, "fiber_g": 5},
                "dietitian_tip": "Adding green peas to potato rice boosts dietary protein and lowers the overall glycemic index of the meal."
            }
        }

        core_meta = {
            "khichdi": ("gujarati", "gujarati thali dinner lunch light", "GUJARATI COMFORT", "Equal ratio split yellow moong dal and rice with carrots, peas, and a gentle cumin-hing tadka."),
            "thepla": ("gujarati", "gujarati farsan breakfast snack", "HIGH FIBER", "Whole wheat and besan flatbread kneaded with fresh fenugreek leaves, ajwain, and homemade curd."),
            "poha": ("gujarati", "gujarati breakfast snack", "TRADITIONAL BREAKFAST", "Flattened rice tossed with roasted peanuts, curry leaves, carrots, green peas, and fresh lemon."),
            "kadhi": ("gujarati", "gujarati thali dinner lunch light", "PROBIOTIC GUT HEALTH", "Fresh curd whisked with besan, tempered with methi seeds, curry leaves, hing, and ginger."),
            "chilla": ("indian", "indian breakfast snack high-protein", "HIGH PROTEIN VEG", "Savory lentil crepe stuffed with grated paneer and herbs, served with mint chutney."),
            "pulao": ("indian", "indian lunch dinner high-protein", "COMPLETE PROTEIN", "Aromatic Basmati rice tossed with paneer cubes, whole spices, green peas, and cooling raita."),
            "dal_rice": ("indian", "indian lunch dinner", "EVERYDAY COMFORT", "Piping hot yellow moong dal tempered with cumin and tomato served over steamed rice."),
            "rajma_rice": ("indian", "indian lunch high-protein", "NORTH INDIAN CLASSIC", "High-fiber red kidney beans simmered in onion-tomato masala with steamed jeera rice."),
            "chole": ("indian", "indian lunch dinner high-protein", "LOW-GI PROTEIN", "Spiced Amritsari chickpeas cooked in tangy tomato-ginger gravy with whole wheat phulkas."),
            "upma": ("indian", "indian breakfast", "LIGHT BREAKFAST", "Roasted semolina cooked with colorful vegetables, curry leaves, and crunchy peanuts."),
            "idli": ("indian", "indian breakfast light", "FERMENTED PROBIOTIC", "Steamed fermented rice-urad cakes paired with high-fiber vegetable sambar."),
            "paneer": ("indian", "indian lunch dinner high-protein", "CASEIN PROTEIN", "Fresh paneer bhurji or palak paneer cooked with aromatic spices and soft phulkas."),
            "oats": ("global", "indian breakfast light", "BETA-GLUCAN BOWL", "Rolled oats simmered with crunchy Indian vegetables, cumin, and lemon."),
            "pasta": ("global", "global lunch dinner", "WHOLE GRAIN", "Whole wheat pasta tossed with broccoli, peppers, garlic, and fresh tomato herb sauce."),
            "aloo_rice": ("indian", "indian lunch dinner", "HOMESTYLE ONE-POT", "Fragrant basmati rice cooked with cubed potatoes, green peas, and mild spices.")
        }
        for key, (cuisine, cat, badge, desc) in core_meta.items():
            if key in core_recipes:
                core_recipes[key].setdefault("cuisine", cuisine)
                core_recipes[key].setdefault("category", cat)
                core_recipes[key].setdefault("badge", badge)
                core_recipes[key].setdefault("description", desc)

        core_recipes.update(get_gujarati_recipes())
        return core_recipes

    def get_all_recipes_summary(self):
        """Returns lightweight metadata for every recipe to populate Recipe Studio."""
        db = self.get_recipe_database()
        items = []
        for key, rec in db.items():
            nut = rec.get("nutrition_per_serving", {})
            ing_list = [
                f"{int(i['qty']) if i['qty'] == int(i['qty']) else i['qty']} {i['unit']} {i['item']}"
                for i in rec.get("base_ingredients", [])
            ]
            items.append({
                "dish_key": key,
                "name": rec.get("name", key.title()),
                "cuisine": rec.get("cuisine", "indian"),
                "category": rec.get("category", "indian"),
                "badge": rec.get("badge", "HOMESTYLE"),
                "description": rec.get("description", ""),
                "prep_time": rec.get("prep_time", "10 mins"),
                "cook_time": rec.get("cook_time", "15 mins"),
                "servings": rec.get("base_servings", 2),
                "calories": nut.get("calories", 300),
                "protein_g": nut.get("protein_g", 10),
                "carbs_g": nut.get("carbs_g", 40),
                "fats_g": nut.get("fats_g", 8),
                "fiber_g": nut.get("fiber_g", 4),
                "ingredients_text": " ".join(ing_list).lower()
            })
        return items

    def get_recipe_for_dish(self, dish_query, servings=None):
        """
        Returns structured recipe dictionary matching dish query.
        Guarantees keys: name, ingredients (list of str), steps, calories, protein_g, carbs_g, fats_g.
        """
        dish_clean = (dish_query or "").lower().strip()
        db = self.get_recipe_database()

        alias_map = {
            "dhokla": "khaman_dhokla",
            "khaman": "khaman_dhokla",
            "idada": "khatta_dhokla",
            "locho": "surti_locho",
            "rotlo": "rotlo_olo",
            "ringan olo": "rotlo_olo",
            "tuvar dal": "gujarati_dal",
            "gol papdi": "sukhdi",
            "lauki halwa": "dudhi_halwa",
            "fada lapsi": "lapsi",
            "buttermilk": "chaas"
        }

        matched_key = None
        if dish_clean in db:
            matched_key = dish_clean
        else:
            for alias, target in alias_map.items():
                if alias in dish_clean and target in db:
                    matched_key = target
                    break

        if not matched_key:
            for key in sorted(db.keys(), key=len, reverse=True):
                r = db[key]
                key_space = key.replace("_", " ")
                if key in dish_clean or key_space in dish_clean or dish_clean in key or dish_clean in r["name"].lower() or r["name"].lower() in dish_clean:
                    matched_key = key
                    break

        if not matched_key:
            matched_key = "khichdi"

        rec = db[matched_key].copy()
        base_servings = float(rec.get("base_servings", 2))
        target_servings = int(servings) if servings and int(servings) > 0 else int(base_servings)
        scale = target_servings / base_servings
        rec["servings"] = target_servings

        # Build ingredients as list of strings for API and backward-compatibility
        if "base_ingredients" in rec:
            rec["ingredients"] = []
            for i in rec["base_ingredients"]:
                qty = round(i["qty"] * scale, 2)
                qty_str = f"{int(qty)}" if qty == int(qty) else f"{qty:g}"
                rec["ingredients"].append(f"{qty_str} {i['unit']} {i['item']}")
        else:
            rec["ingredients"] = []

        nut = rec.get("nutrition_per_serving", {})
        rec["calories"] = nut.get("calories", 350)
        rec["protein_g"] = nut.get("protein_g", 14)
        rec["carbs_g"] = nut.get("carbs_g", 50)
        rec["fats_g"] = nut.get("fats_g", 8)
        rec["fiber_g"] = nut.get("fiber_g", 5)

        return rec

    def extract_conversation_context(self, chat_history):
        """
        Inspects the recent chat history to extract the active dish,
        active recipe, suggested dishes, servings, and active modifications.
        """
        context = {
            "active_dish": None,
            "active_servings": 2,
            "active_modifications": [],
            "last_suggestions": [],
            "last_intent": None
        }

        if not chat_history:
            return context

        db = self.get_recipe_database()

        # Look backwards through history
        for item in reversed(chat_history[-6:]):
            text = str(item.get("content") or item.get("text", "")).lower()

            # Check for suggestions list
            if "1." in text and "2." in text:
                suggestions = []
                for line in text.split("\n"):
                    line_clean = line.strip()
                    if line_clean.startswith("1.") or line_clean.startswith("2.") or line_clean.startswith("3."):
                        dish_name = line_clean.split(":", 1)[0].replace("1.", "").replace("2.", "").replace("3.", "").replace("**", "").strip()
                        if dish_name:
                            suggestions.append(dish_name)
                if suggestions and not context["last_suggestions"]:
                    context["last_suggestions"] = suggestions

            # Check for active dish
            for key, rec in db.items():
                if key in text or rec["name"].lower() in text:
                    if not context["active_dish"]:
                        context["active_dish"] = key
                    break

            # Check for servings
            if "for 4" in text or "4 people" in text:
                context["active_servings"] = 4
            elif "for 2" in text or "2 people" in text:
                context["active_servings"] = 2

        return context

    def classify_food_intent(self, user_message, context, user_profile):
        """
        Classifies user message into one of the 9 core intent categories
        using semantic analysis, context memory, and entity extraction.
        """
        msg = user_message.lower().strip()
        db = self.get_recipe_database()

        # Spellings mapping for common casual spellings (longest phrases first)
        spelling_map = [
            ("khatta dhokla", "khatta_dhokla"), ("white dhokla", "khatta_dhokla"), ("idada", "khatta_dhokla"),
            ("khaman dhokla", "khaman_dhokla"), ("nylon khaman", "khaman_dhokla"),
            ("besan chilla", "chilla"), ("ringan olo", "rotlo_olo"), ("ringan no olo", "rotlo_olo"),
            ("gol papdi", "sukhdi"), ("lauki halwa", "dudhi_halwa"), ("fada lapsi", "lapsi"),
            ("kichdi", "khichdi"), ("khichri", "khichdi"), ("khichadi", "khichdi"),
            ("thepala", "thepla"), ("theplas", "thepla"),
            ("pulaav", "pulao"), ("pulav", "pulao"), ("biriyani", "biryani"),
            ("cheela", "chilla"), ("chila", "chilla"),
            ("chhole", "chole"), ("rotli", "thepla"),
            ("khaman", "khaman_dhokla"), ("dhokla", "khaman_dhokla"),
            ("rotlo", "rotlo_olo"), ("locho", "surti_locho"),
            ("buttermilk", "chaas"), ("dhal", "dal_rice")
        ]
        for typo, standard in spelling_map:
            if typo in msg and standard not in msg:
                msg = msg.replace(typo, standard)

        # 1. Check for Full Diet Plan Request
        if any(w in msg for w in ["generate my personalized", "full diet plan", "create diet plan", "generate diet plan", "diet chart", "full day meal schedule", "tailored diet plan"]):
            return {"intent": "EXISTING_DIET_PLAN_FOLLOWUP", "dish": None}

        # 2. Check for Live Web Search / Global Diets / Clinical Conditions / International Foods
        web_search_triggers = [
            "search the web", "search web", "google", "look up", "what does research say",
            "dash diet", "dash", "mediterranean diet", "mediterranean", "ketogenic", "keto",
            "intermittent fasting", "fasting protocol", "low-fodmap", "fodmap", "paleo", "carnivore",
            "renal diet", "anti-inflammatory diet", "mind diet",
            "gerd", "acid reflux", "gout", "uric acid", "hashimoto", "fatty liver", "nafld",
            "celiac", "crohn", "ibs", "kidney stone", "gallstone", "triglyceride", "arthritis",
            "shakshuka", "tabbouleh", "tabouli", "kimchi", "ashwagandha", "matcha",
            "moringa", "apple cider vinegar", "avocado toast", "pho", "hummus", "falafel",
            "side effects of", "how to make authentic"
        ]
        has_local_dish = any(k in msg or k.replace("_", " ") in msg for k in db.keys())
        if any(w in msg for w in web_search_triggers) and not has_local_dish and not any(h in msg for h in ["gujarati lunch", "normal indian breakfast", "don't have ghee", "replace onion", "healthy evening snacks", "healthy snacks", "snack"]):
            return {"intent": "WEB_SEARCH_KNOWLEDGE"}

        # 3. Check for Clinical Health/Condition Questions
        if any(w in msg for w in ["blood pressure", "hypertension", "high bp", "diabetes", "blood sugar", "pcos", "pcod", "cholesterol", "thyroid"]):
            return {"intent": "GENERAL_HEALTH_NUTRITION_QUESTION"}

        # 3. Check for Dietary Substitution (e.g. "I don't have ghee", "Can I replace onion?", "Don't have tomatoes")
        sub_triggers = ["don't have", "dont have", "replace", "substitute", "instead of", "without", "no ghee", "no onion", "no tomato", "no tomatoes", "no broccoli", "no avocado", "no quinoa"]
        if any(w in msg for w in sub_triggers):
            target = None
            if "ghee" in msg: target = "ghee"
            elif "onion" in msg: target = "onion"
            elif "tomato" in msg: target = "tomatoes"
            elif "broccoli" in msg: target = "broccoli"
            elif "avocado" in msg: target = "avocado"
            elif "quinoa" in msg: target = "quinoa"
            elif "chia" in msg: target = "chia seeds"

            return {
                "intent": "DIETARY_SUBSTITUTION",
                "target": target or "ingredient",
                "dish": context.get("active_dish") or "khichdi"
            }

        # 4. Check for Selection from Previous Suggestions ("Make the first one", "Make option 2")
        if any(w in msg for w in ["make the first", "make first", "first one", "option 1", "make the second", "second one", "option 2", "make the third", "third one"]):
            selected_idx = 0
            if "second" in msg or "option 2" in msg: selected_idx = 1
            if "third" in msg or "option 3" in msg: selected_idx = 2

            dish = None
            if context.get("last_suggestions") and len(context["last_suggestions"]) > selected_idx:
                sug_name = context["last_suggestions"][selected_idx].lower()
                for key in sorted(db.keys(), key=len, reverse=True):
                    if key in sug_name or key.replace("_", " ") in sug_name:
                        dish = key
                        break
            if not dish:
                dish = context.get("active_dish") or "khichdi"
            return {"intent": "RECIPE_REQUEST", "dish": dish, "servings": context.get("active_servings", 2)}

        # 5. Check for Recipe Modification (e.g., "Make it high protein", "Make it for 4 people", "Make it less spicy", "Make this vegetarian")
        is_mod_command = any(msg.startswith(w) for w in ["make it", "make this", "make my", "for 4", "for 2", "scale to", "change to"]) or \
                         any(w in msg for w in ["for 4 people", "for 2 people", "less spicy", "make this vegetarian", "make it vegan", "make it healthier", "make it low calorie", "make it high protein"])

        if is_mod_command:
            dish = context.get("active_dish") or "khichdi"
            for key in sorted(db.keys(), key=len, reverse=True):
                if key in msg or key.replace("_", " ") in msg:
                    dish = key
                    break

            servings = context.get("active_servings", 2)
            if "4 people" in msg or "for 4" in msg: servings = 4
            elif "2 people" in msg or "for 2" in msg: servings = 2

            mods = []
            if "high protein" in msg or "protein" in msg: mods.append("high-protein")
            if "low calorie" in msg or "low cal" in msg: mods.append("low-calorie")
            if "healthier" in msg or "healthy" in msg: mods.append("healthier")
            if "vegetarian" in msg: mods.append("vegetarian")
            if "vegan" in msg: mods.append("vegan")
            if "less spicy" in msg or "mild" in msg: mods.append("less-spicy")
            if "breakfast" in msg: mods.append("for-breakfast")
            if "no onion" in msg or "remove onion" in msg: mods.append("no-onion")
            if "no ghee" in msg or "replace ghee" in msg: mods.append("no-ghee")

            return {
                "intent": "RECIPE_MODIFICATION",
                "dish": dish,
                "servings": servings,
                "modifications": mods
            }

        # 6. Check for Nutrition Information (e.g. "How many calories does it have?", "Is khichdi healthy?", "Macros in poha")
        if any(w in msg for w in ["how many calories", "how many carbs", "how much protein", "is it healthy", "is khichdi healthy", "nutrition of", "macros in"]):
            dish = context.get("active_dish")
            for key in sorted(db.keys(), key=len, reverse=True):
                if key in msg or key.replace("_", " ") in msg:
                    dish = key
                    break
            return {"intent": "NUTRITION_INFORMATION", "dish": dish or "khichdi"}

        # 7. Check for Meal Suggestions / Options (e.g., "What should I eat for dinner?", "What should I have for a healthy Gujarati lunch?", "Give me a high protein breakfast", "I want something light", "Give me something healthy with paneer")
        is_suggestion_query = any(w in msg for w in [
            "what should i eat", "what can i eat", "what should i have", "what can i have", "something light", "something healthy with",
            "give me something", "high protein breakfast", "high protein target", "high protein", "healthy snacks",
            "evening snacks", "snack options", "breakfast options", "lunch options", "dinner options", "normal indian breakfast",
            "gujarati lunch", "light dinner", "simple normal household food", "normal household food"
        ])
        if is_suggestion_query:
            meal_type = "dinner" if any(w in msg for w in ["dinner", "tonight", "night"]) else \
                        "breakfast" if "breakfast" in msg else \
                        "lunch" if "lunch" in msg else \
                        "snack" if any(w in msg for w in ["snack", "evening"]) else None
            return {
                "intent": "MEAL_SUGGESTION",
                "meal_type": meal_type,
                "is_light": "light" in msg,
                "is_high_protein": "protein" in msg,
                "ingredient_focus": "paneer" if "paneer" in msg else None,
                "is_household": any(w in msg for w in ["household", "dal chawal", "roti sabzi", "simple normal"])
            }

        # 8. Check for Ingredient-Based Cooking (e.g. "I have rice and moong dal", "What can I make with potatoes and rice?")
        is_ing_query = msg.startswith("i have ") or msg.startswith("have ") or \
                       any(w in msg for w in ["what can i make with", "what can i cook with", "cook with these ingredients"]) or \
                       (" i have " in msg and "what should i have" not in msg and "what can i have" not in msg)
        if is_ing_query:
            ing_text = msg.replace("i have", "").replace("what can i make with", "").replace("what can i cook with", "").replace("potatoes", "potato").strip()
            return {"intent": "INGREDIENT_BASED_MEAL", "ingredient_query": ing_text}

        # 9. Check for Direct Recipe Request (e.g., "Make me khichdi", "I want khichdi", "How to cook dal rice", "Give me oats", "Can you make me pasta")
        found_dish = None
        for key in sorted(db.keys(), key=len, reverse=True):
            if key in msg or key.replace("_", " ") in msg:
                found_dish = key
                break

        if found_dish and any(w in msg for w in ["make", "want", "cook", "give me", "how to", "how do", "recipe", "prepare", "eat", "healthy"]):
            servings = 4 if ("4 people" in msg or "for 4" in msg) else 2
            mods = ["high-protein"] if "high protein" in msg else []
            return {"intent": "RECIPE_REQUEST", "dish": found_dish, "servings": servings, "modifications": mods}

        # Fallback if a dish name is directly provided
        if found_dish:
            return {"intent": "RECIPE_REQUEST", "dish": found_dish, "servings": 2}

        return {"intent": "GENERAL_FOOD_QUESTION"}

    def format_recipe_markdown(self, recipe, servings=2, modifications=None, user_profile=None):
        """
        Formats a structured, readable recipe response according to clinical requirements.
        """
        mods = modifications or []
        mod_title = ""
        if "high-protein" in mods: mod_title = " (High-Protein Edition)"
        elif "low-calorie" in mods: mod_title = " (Light & Low-Calorie)"
        elif "vegan" in mods: mod_title = " (100% Vegan)"
        elif "less-spicy" in mods: mod_title = " (Mild & Gentle Spiced)"

        scale_factor = servings / float(recipe.get("base_servings", 2))

        # Scale ingredients
        scaled_ingredients = []
        for ing in recipe.get("base_ingredients", []):
            qty = round(ing["qty"] * scale_factor, 1)
            qty_str = f"{int(qty)}" if qty == int(qty) else f"{qty}"
            scaled_ingredients.append(f"{qty_str} {ing['unit']} {ing['item']}")

        # Apply modifications to ingredients
        if "high-protein" in mods:
            scaled_ingredients.append(f"{int(50 * scale_factor)}g fresh paneer cubes or sprouted moong (added for extra protein)")
        if "no-ghee" in mods:
            scaled_ingredients = [i.replace("pure cow ghee", "cold-pressed groundnut or olive oil") for i in scaled_ingredients]
        if "no-onion" in mods:
            scaled_ingredients = [i for i in scaled_ingredients if "onion" not in i.lower()]

        # Adjust Nutrition per serving
        nut = recipe.get("nutrition_per_serving", {"calories": 350, "protein_g": 12, "carbs_g": 50, "fats_g": 8, "fiber_g": 5}).copy()
        if "high-protein" in mods:
            nut["protein_g"] += 10
            nut["calories"] += 60
        elif "low-calorie" in mods:
            nut["calories"] = max(nut["calories"] - 50, 180)
            nut["fats_g"] = max(nut["fats_g"] - 3, 3)

        tip = recipe.get("dietitian_tip", "Using whole spices and cooking on moderate heat preserves vital micronutrients.")
        if user_profile and user_profile.get("disease_condition") and user_profile.get("disease_condition") != "none":
            tip += f" This preparation aligns well with your {user_profile.get('disease_condition')} health goals."

        reply = f"### 🍲 **{recipe['name']}{mod_title}**\n" \
                f"⏱ **Prep:** {recipe.get('prep_time', '10 mins')} | **Cook:** {recipe.get('cook_time', '15 mins')} | **Servings:** {servings} people\n\n" \
                f"#### 🛒 **Ingredients:**\n" + "\n".join([f"• {i}" for i in scaled_ingredients]) + "\n\n" \
                f"#### ⏱ **Preparation:**\n• {recipe.get('prep_instructions', 'Rinse and chop fresh ingredients.')}\n\n" \
                f"#### 👨‍🍳 **Cooking Instructions:**\n" + "\n".join([f"{idx+1}. {s}" for idx, s in enumerate(recipe.get('steps', []))]) + "\n\n" \
                f"#### 📊 **Approximate Nutrition (Per Serving):**\n" \
                f"• **Calories:** ~{nut['calories']} kcal\n" \
                f"• **Protein:** ~{nut['protein_g']}g\n" \
                f"• **Carbohydrates:** ~{nut['carbs_g']}g\n" \
                f"• **Healthy Fats:** ~{nut['fats_g']}g\n" \
                f"• **Dietary Fiber:** ~{nut.get('fiber_g', 5)}g\n" \
                f"*(Note: Nutritional values are dietary estimates based on standard home portioning)*\n\n" \
                f"#### 💡 **WellPlate Health Tip:**\n{tip}"

        return reply

    def process_chat_message(self, user_message, chat_history, user_profile):
        """
        Unified natural language food, recipe, and clinical nutrition processor.
        Detects intent dynamically, maintains multi-turn context, and provides
        rich, structured, and personalized responses.
        """
        targets = self.calculate_exact_nutrition_targets(user_profile)
        context = self.extract_conversation_context(chat_history)
        intent_data = self.classify_food_intent(user_message, context, user_profile)
        intent = intent_data["intent"]
        db = self.get_recipe_database()

        # -------------------------------------------------------------
        # 0. LIVE WEB SEARCH & GLOBAL NUTRITION KNOWLEDGE
        # -------------------------------------------------------------
        if intent == "WEB_SEARCH_KNOWLEDGE" or any(w in user_message.lower() for w in ["search the web", "search web", "dash diet", "mediterranean diet", "shakshuka", "tabbouleh", "gout", "gerd", "hashimoto", "uric acid"]):
            web_res = self.web_search_engine.research_and_answer(user_message, user_profile, chat_history)
            return {
                "reply": web_res["reply"],
                "diet_plan": None,
                "has_plan": False,
                "intent": "WEB_SEARCH_KNOWLEDGE",
                "sources": web_res.get("sources", [])
            }

        # -------------------------------------------------------------
        # 1. EXISTING DIET PLAN GENERATION
        # -------------------------------------------------------------
        if intent == "EXISTING_DIET_PLAN_FOLLOWUP":
            plan = self.generate_clinical_diet_plan(user_profile, custom_notes=user_message)
            reply = f"I have generated your personalized **{plan['title']}**! 🥗\n\n" \
                    f"**Daily Calorie & Macro Target:**\n" \
                    f"• **Calories:** {targets['daily_calories']} kcal/day\n" \
                    f"• **Protein:** {targets['protein_g']}g/day ({round(targets['protein_g']*4/targets['daily_calories']*100)}%)\n" \
                    f"• **Carbohydrates:** {targets['carbs_g']}g/day\n" \
                    f"• **Healthy Fats:** {targets['fats_g']}g/day\n" \
                    f"• **Water Requirement:** {targets['water_liters']} Liters ({targets['water_glasses']} glasses) daily\n\n" \
                    f"The plan features familiar Indian household meals with balanced portions. Click **'Apply to My Meal Plan'** to sync it with your dashboard!"
            return {"reply": reply, "diet_plan": plan, "has_plan": True, "intent": intent}

        # -------------------------------------------------------------
        # 2. RECIPE REQUEST
        # -------------------------------------------------------------
        if intent == "RECIPE_REQUEST":
            dish_key = intent_data.get("dish") or "khichdi"
            recipe = db.get(dish_key) or db["khichdi"]
            servings = intent_data.get("servings") or context.get("active_servings", 2)
            mods = intent_data.get("modifications") or []

            reply = self.format_recipe_markdown(recipe, servings=servings, modifications=mods, user_profile=user_profile)
            return {"reply": reply, "diet_plan": None, "has_plan": False, "intent": intent, "active_dish": dish_key}

        # -------------------------------------------------------------
        # 3. RECIPE MODIFICATION (e.g. "Make it high protein", "Make it for 4 people")
        # -------------------------------------------------------------
        if intent == "RECIPE_MODIFICATION":
            dish_key = intent_data.get("dish") or context.get("active_dish") or "khichdi"
            recipe = db.get(dish_key) or db["khichdi"]
            servings = intent_data.get("servings") or context.get("active_servings", 2)
            mods = intent_data.get("modifications") or ["high-protein"]

            reply = f"I have customized the **{recipe['name']}** based on your request:\n\n" + \
                    self.format_recipe_markdown(recipe, servings=servings, modifications=mods, user_profile=user_profile)
            return {"reply": reply, "diet_plan": None, "has_plan": False, "intent": intent, "active_dish": dish_key}

        # -------------------------------------------------------------
        # 4. DIETARY SUBSTITUTION (e.g. "I don't have ghee", "Can I replace onion?")
        # -------------------------------------------------------------
        if intent == "DIETARY_SUBSTITUTION":
            target = intent_data.get("target", "ingredient").lower()
            dish_key = context.get("active_dish") or "khichdi"
            dish_name = db.get(dish_key, {}).get("name", "your recipe")

            if "ghee" in target:
                reply = f"Yes, absolutely! In **{dish_name}**, you can replace ghee with:\n\n" \
                        f"• **Cold-Pressed Groundnut Oil or Mustard Oil (1 tsp):** Adds a wonderful traditional nutty aroma and heart-healthy monounsaturated fats.\n" \
                        f"• **Light Olive Oil (1 tsp):** Ideal for neutral tempering.\n\n" \
                        f"**How to temper:** Heat the oil on medium flame, let cumin seeds (jeera) and hing crackle, then continue with the rest of the cooking steps as usual."
            elif "onion" in target:
                reply = f"You can make **{dish_name}** delicious without onions (Jain/Sattvic style):\n\n" \
                        f"• **For Aromatics:** Increase fresh grated ginger by 1/2 tsp and add a generous pinch of asafoetida (Hing).\n" \
                        f"• **For Body & Texture:** Add finely grated carrots, cabbage, or peeled bottle gourd (lauki) into the tempering.\n\n" \
                        f"The dish will taste light, fresh, and soothing to the stomach!"
            elif "tomato" in target:
                reply = f"If you don't have tomatoes for **{dish_name}**, you can substitute with:\n\n" \
                        f"• **Fresh Lemon Juice (1 tbsp):** Squeezed at the end of cooking for bright acidity.\n" \
                        f"• **Amchur Powder (Dry Mango, 1/2 tsp):** Adds authentic tangy flavor.\n" \
                        f"• **Whisked Homemade Curd (2 tbsp):** Provides a mild, creamy tartness."
            elif "broccoli" in target or "avocado" in target:
                reply = "You **never need expensive or hard-to-find ingredients**! Here are perfect household swaps:\n\n" \
                        "• **Instead of Broccoli / Zucchini:** Use fresh **Lauki (bottle gourd), Turai (ridge gourd), Bhindi (okra), Cauliflower (Gobi), or Green Peas**.\n" \
                        "• **Instead of Avocado / Olive Oil:** Use **Cold-pressed Groundnut/Mustard oil, Roasted Peanuts, and pure Cow Ghee**.\n" \
                        "• **Instead of Quinoa:** Use **Split Yellow Moong Dal, Dalia (broken wheat), or Bajra/Jowar Rotlo**."
            else:
                reply = f"For **{dish_name}**, you can easily substitute {target} with local kitchen staples. Tell me what ingredients you have on hand and I will tailor the recipe!"

            return {"reply": reply, "diet_plan": None, "has_plan": False, "intent": intent, "active_dish": dish_key}

        # -------------------------------------------------------------
        # 5. INGREDIENT-BASED MEAL SUGGESTIONS
        # -------------------------------------------------------------
        if intent == "INGREDIENT_BASED_MEAL":
            query = intent_data.get("ingredient_query", "").lower()

            if "potato" in query or "aloo" in query:
                sugs = [
                    ("Fragrant Aloo Matar Pulao", "aloo_rice", "Rice tossed with cubed potatoes, peas, cumin, and mild spices (~380 kcal)"),
                    ("Homestyle Jeera Aloo with Phulkas", "thepla", "Spiced cumin potatoes paired with 2 soft phulkas and fresh curd (~340 kcal)"),
                    ("Aloo Dalia Khichdi", "khichdi", "Comforting broken wheat cooked with potatoes, moong dal, and vegetables (~320 kcal)")
                ]
            elif "rice" in query and ("dal" in query or "moong" in query):
                sugs = [
                    ("Nutritious Moong Dal Vegetable Khichdi", "khichdi", "1:1 ratio yellow moong dal and rice with carrots, peas, and cumin tadka (~380 kcal)"),
                    ("Comfort Yellow Moong Dal with Steamed Rice", "dal_rice", "Piping hot yellow dal served over fluffy rice with cucumber kachumber (~390 kcal)"),
                    ("High-Protein Paneer Vegetable Pulao", "pulao", "Rice tossed with paneer cubes, whole spices, and cooling mint raita (~460 kcal)")
                ]
            else:
                sugs = [
                    ("Nutritious Moong Dal Vegetable Khichdi", "khichdi", "Equal ratio yellow moong dal and rice with vegetables (~380 kcal)"),
                    ("High-Fiber Vegetable Poha", "poha", "Flattened rice tossed with roasted peanuts, curry leaves, and lemon (~320 kcal)"),
                    ("Vegetable Masala Oats Bowl", "oats", "Rolled oats simmered with fresh vegetables and cumin (~280 kcal)")
                ]

            reply = f"With your available ingredients, here are **3 wholesome, balanced meals** you can make right now:\n\n" + \
                    f"1. **{sugs[0][0]}:** {sugs[0][2]}\n" + \
                    f"2. **{sugs[1][0]}:** {sugs[1][2]}\n" + \
                    f"3. **{sugs[2][0]}:** {sugs[2][2]}\n\n" + \
                    f"👉 *Which one would you like to prepare? Simply say **'Make the first one'** or name any dish to get the full step-by-step recipe!*"

            return {
                "reply": reply,
                "diet_plan": None,
                "has_plan": False,
                "intent": intent,
                "suggestions": [s[0] for s in sugs],
                "active_dish": sugs[0][1]
            }

        # -------------------------------------------------------------
        # 6. NUTRITION INFORMATION
        # -------------------------------------------------------------
        if intent == "NUTRITION_INFORMATION":
            dish_key = intent_data.get("dish") or context.get("active_dish") or "khichdi"
            rec = db.get(dish_key) or db["khichdi"]
            nut = rec["nutrition_per_serving"]

            reply = f"Here is the approximate nutritional breakdown for one standard home serving of **{rec['name']}**:\n\n" \
                    f"• **Calories:** ~{nut['calories']} kcal\n" \
                    f"• **Protein:** ~{nut['protein_g']} g\n" \
                    f"• **Carbohydrates:** ~{nut['carbs_g']} g\n" \
                    f"• **Healthy Fats:** ~{nut['fats_g']} g\n" \
                    f"• **Dietary Fiber:** ~{nut.get('fiber_g', 5)} g\n\n" \
                    f"💡 *Dietitian Insight:* {rec.get('dietitian_tip', 'A balanced Indian meal supporting steady glucose and sustained satiety.')}"

            return {"reply": reply, "diet_plan": None, "has_plan": False, "intent": intent, "active_dish": dish_key}

        # -------------------------------------------------------------
        # 7. MEAL SUGGESTIONS (Dinner, Breakfast, High-Protein, Light, Snacks, Household)
        # -------------------------------------------------------------
        if intent == "MEAL_SUGGESTION":
            meal_type = intent_data.get("meal_type")
            is_light = intent_data.get("is_light")
            is_protein = intent_data.get("is_high_protein")
            has_paneer = intent_data.get("ingredient_focus") == "paneer"
            is_household = intent_data.get("is_household")

            if is_household:
                reply = "Yes, absolutely! Everyday homestyle Indian cooking is complete, balanced, and perfectly aligned with your health targets:\n\n" \
                        "• **Whole Wheat Phulkas / Rotlis:** High-fiber complex carbohydrates.\n" \
                        "• **Gujarati Tuvar Dal or Moong Dal:** Essential plant-based protein & amino acids.\n" \
                        "• **Seasonal Shaak / Sabzi (Bhindi, Lauki, Turai):** Micronutrients, potassium, and soluble fiber.\n" \
                        "• **Steamed Rice:** Easily digestible energy when paired with dal.\n" \
                        "• **Fresh Kachumber Salad & Spiced Chaas:** Natural enzymes, probiotics, and electrolyte hydration.\n\n" \
                        "You don't need fancy diet foods—simple home cooking with controlled oil and generous dal fulfills all nutritional goals!"
            elif has_paneer:
                reply = "Here are **3 delicious, healthy dinner options featuring paneer**:\n\n" \
                        "1. **High-Protein Paneer Vegetable Pulao:** ~460 kcal | 24g Protein (Aromatic Basmati with toasted paneer & raita)\n" \
                        "2. **Paneer Bhurji with 2 Phulkas & Salad:** ~380 kcal | 24g Protein (Scrambled paneer with onions, tomatoes & kasuri methi)\n" \
                        "3. **Palak Paneer with Yellow Dal & Steamed Rice:** ~440 kcal | 22g Protein (Iron-rich spinach puree with paneer cubes)\n\n" \
                        "Say *'Make me paneer pulao'* or *'Make paneer bhurji'* to see the full cooking steps!"
            elif meal_type == "breakfast" and not is_protein:
                reply = "Here are **5 wholesome, everyday Indian breakfast options**:\n\n" \
                        "1. **Vegetable Poha with Roasted Peanuts & Lemon:** ~320 kcal | Light, rich in iron & healthy fats.\n" \
                        "2. **Soft Methi Thepla with Homemade Curd:** ~290 kcal | High fiber & gut-soothing.\n" \
                        "3. **Moong Dal / Besan Chilla with Paneer:** ~340 kcal | 22g plant protein.\n" \
                        "4. **Steamed Idlis with High-Fiber Vegetable Sambar:** ~320 kcal | Probiotic fermented energy.\n" \
                        "5. **Vegetable Upma with Peanuts:** ~310 kcal | Mineral-rich & satisfying.\n\n" \
                        "Which breakfast would you like to make?"
            elif is_protein or "high protein" in user_message.lower():
                reply = f"To easily hit your **{targets['protein_g']}g daily protein target** on an Indian vegetarian diet, incorporate these power foods:\n\n" \
                        "1. **Paneer (100-120g):** ~18-24g protein (Paneer bhurji, grilled paneer, or palak paneer)\n" \
                        "2. **Moong Dal / Besan Chilla:** ~22g protein (Split yellow moong or chickpea flour with grated paneer)\n" \
                        "3. **Sprouted Moong & Kala Chana:** ~14-16g protein (Boiled sprouts chaat with lemon & roasted chana)\n" \
                        "4. **Thick Gujarati Dal & Sambar:** ~12-16g protein per large bowl\n" \
                        "5. **Fresh Curd (Dahi) & Jeera Chaas:** ~6-8g bioavailable protein\n\n" \
                        "Say *'Make me chilla'* or *'Make paneer pulao'* to see a full high-protein recipe!"
            elif meal_type == "lunch":
                reply = "Here is an authentic, balanced **Gujarati Lunch Thali** tailored to your targets:\n\n" \
                        "• **2-3 soft whole wheat Phulkas / Rotlis** (light ghee)\n" \
                        "• **1 large katori Gujarati Tuvar Dal** (protein & comfort)\n" \
                        "• **1 katori seasonal Shaak / Sabzi** (Bhindi Sambhariya or Lauki Chana Dal)\n" \
                        "• **1/2 cup steamed Rice**\n" \
                        "• **Fresh Kachumber Salad** (cucumber, tomato, coriander & lemon)\n" \
                        "• **1 large glass spiced Jeera Chaas** (digestive probiotic)\n\n" \
                        "This meal delivers sustained midday energy without afternoon sluggishness!"
            elif meal_type == "snack" or "snack" in user_message.lower():
                reply = "Here are **4 healthy, low-glycemic Indian evening snacks**:\n\n" \
                        "1. **Roasted Spiced Makhana (Fox Nuts):** Light, crunchy, and mineral-dense.\n" \
                        "2. **Roasted Kala Chana (Black Chickpeas):** High in plant protein and slow-digesting complex carbs.\n" \
                        "3. **Boiled Moong Sprouts Chaat:** Tossed with diced tomatoes, green chillies, lemon, and rock salt.\n" \
                        "4. **Spiced Jeera Chaas (Buttermilk):** Cooling probiotic hydrator with zero heavy calories.\n\n" \
                        "Pair with a cup of green tea or ginger-cardamom tea!"
            elif meal_type == "dinner" or is_light:
                reply = "For a light, gut-friendly dinner that won't disrupt your sleep, here are top recommendations:\n\n" \
                        "1. **Moong Dal Vegetable Khichdi + Gujarati Kadhi:** ~380 kcal | Gentle on digestion, rich in electrolytes.\n" \
                        "2. **High-Protein Paneer Vegetable Pulao + Cucumber Mint Raita:** ~460 kcal | 24g complete protein.\n" \
                        "3. **2 Whole Wheat Phulkas + Lauki Chana Dal Shaak / Dalia:** ~360 kcal | High fiber, soothing overnight.\n\n" \
                        "Would you like the full recipe for any of these options?"
            else:
                reply = "Here are balanced everyday Indian meal suggestions:\n\n" \
                        "• **Breakfast:** Poha or Methi Thepla with Curd\n" \
                        "• **Lunch:** 2 Phulkas + Gujarati Tuvar Dal + Bhindi Shaak + Rice + Chaas\n" \
                        "• **Snack:** Roasted Makhana or Kala Chana\n" \
                        "• **Dinner:** Moong Dal Khichdi with Kadhi or Paneer Pulao\n\n" \
                        "What meal would you like to explore or customize?"

            return {"reply": reply, "diet_plan": None, "has_plan": False, "intent": intent}

        # -------------------------------------------------------------
        # 8. CLINICAL & HEALTH QUESTIONS
        # -------------------------------------------------------------
        msg_lower = user_message.lower()
        if "pcos" in msg_lower or "pcod" in msg_lower:
            reply = "For **PCOS / PCOD Management in an Indian Diet**:\n\n" \
                    f"1. **Protein Target:** Aim for **{targets['protein_g']}g daily** (Moong chilla, paneer, sprouts, dal) to stabilize insulin spikes.\n" \
                    "2. **Carbohydrate Quality:** Prefer Methi Thepla, Bajra/Jowar Rotlo, and Dalia over refined maida and white sugar.\n" \
                    "3. **Herbal Additions:** Spearmint tea (reduces excess androgens), 1 tbsp soaked flaxseeds (Alsi), and 1/2 tsp cinnamon in warm water.\n" \
                    f"4. **Hydration:** Drink **{targets['water_liters']}L water daily**."
            return {"reply": reply, "diet_plan": None, "has_plan": False, "intent": "GENERAL_HEALTH_NUTRITION_QUESTION"}

        if "diabetes" in msg_lower or "sugar" in msg_lower:
            reply = "For **Diabetes & Blood Sugar Control**:\n\n" \
                    f"1. **Daily Calorie Target:** {targets['daily_calories']} kcal with **{targets['protein_g']}g protein**.\n" \
                    "2. **The 3-Step Glucose Flattening Order:** Eat salad/Kachumber FIRST, Dal/Paneer/Sabzi SECOND, and Roti/Rice LAST to reduce blood glucose spikes by up to 40%!\n" \
                    "3. **Vegetables to Prioritize:** Karela (bitter gourd), Methi (fenugreek), Lauki, Bhindi, and Palak.\n" \
                    "4. **Post-Meal Walk:** Take a 10-15 minute gentle stroll (Shatapawali) after lunch and dinner."
            return {"reply": reply, "diet_plan": None, "has_plan": False, "intent": "GENERAL_HEALTH_NUTRITION_QUESTION"}

        if "blood pressure" in msg_lower or "hypertension" in msg_lower or "bp" in msg_lower:
            reply = "For **Hypertension & Blood Pressure Regulation**:\n\n" \
                    "1. **Potassium & Magnesium:** Enjoy fresh Papaya, Bananas, Spinach (Palak), Cucumber, and Pomegranate.\n" \
                    "2. **Salt Regulation:** Avoid store-bought pickles (Achar), high-soda papads, and packaged farsan. Flavor with lemon juice, roasted jeera, and fresh herbs.\n" \
                    "3. **Garlic & Ginger:** Include fresh garlic and ginger in everyday dal and sabzi tempering for vascular elasticity.\n" \
                    f"4. **Hydration:** Drink **{targets['water_liters']}L water daily**."
            return {"reply": reply, "diet_plan": None, "has_plan": False, "intent": "GENERAL_HEALTH_NUTRITION_QUESTION"}

        # -------------------------------------------------------------
        # 9. GENERAL ASSISTANT GREETING & DYNAMIC WEB RESEARCH FALLBACK
        # -------------------------------------------------------------
        msg_clean = user_message.strip().lower()
        is_greeting = msg_clean in ["hi", "hello", "hey", "namaste", "good morning", "good evening", "good afternoon", "start", "help", "who are you"]
        
        # If user asked a specific query that didn't match a hardcoded intent and isn't just a greeting, research it on the web
        if len(msg_clean) > 8 and not is_greeting and not any(msg_clean.startswith(g) for g in ["hi ", "hello ", "hey "]):
            web_res = self.web_search_engine.research_and_answer(user_message, user_profile, chat_history)
            return {
                "reply": web_res["reply"],
                "diet_plan": None,
                "has_plan": False,
                "intent": "WEB_SEARCH_KNOWLEDGE",
                "sources": web_res.get("sources", [])
            }

        reply = f"Namaste! I am your **WellPlate AI Dietitian & Nutritionist**. Based on your profile, your daily targets are **{targets['daily_calories']} kcal**, **{targets['protein_g']}g Protein**, and **{targets['water_liters']}L Water**.\n\n" \
                "You can talk to me naturally about any food, recipe, diet, or medical condition! For example:\n" \
                "• *'Make me khichdi'*\n" \
                "• *'What is the DASH diet for blood pressure?'*\n" \
                "• *'How to make authentic Shakshuka?'*\n" \
                "• *'Can I eat tomatoes if I have high uric acid?'*\n" \
                "• *'I don't have ghee, what can I use?'*\n\n" \
                "How can I help you with your health and meals today?"

        return {"reply": reply, "diet_plan": None, "has_plan": False, "intent": "GENERAL_FOOD_QUESTION"}

