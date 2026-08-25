"""
Health Engine: Diagnostic BMI, Lifestyle Scoring, and Clinical Health Analysis
"""
import math

def calculate_bmi(weight_kg, height_cm):
    """Calculate Body Mass Index (BMI = kg / m^2)"""
    if weight_kg <= 0:
        raise ValueError("Weight must be greater than zero.")
    if height_cm <= 0:
        raise ValueError("Height must be greater than zero.")

    height_m = height_cm / 100.0
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 2)

def get_bmi_category(bmi):
    """Classify BMI based on standard WHO guidelines"""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25.0:
        return "Healthy Weight"
    elif bmi < 30.0:
        return "Overweight"
    elif bmi < 35.0:
        return "Obesity Class I"
    else:
        return "Obesity Class II+"

def get_ideal_weight_range(height_cm):
    """Calculate standard healthy weight range (BMI 18.5 - 24.9)"""
    height_m = height_cm / 100.0
    min_w = round(18.5 * (height_m ** 2), 1)
    max_w = round(24.9 * (height_m ** 2), 1)
    return {"min_kg": min_w, "max_kg": max_w}

def get_bmi_gauge_percent(bmi):
    """Returns a 0-100% position for gauge representation"""
    # 15 BMI = 0%, 35 BMI = 100%
    clamped = max(15.0, min(35.0, bmi))
    percent = ((clamped - 15.0) / 20.0) * 100.0
    return round(percent, 1)

def calculate_lifestyle_score(sleep_hours, exercise_minutes, activity_level="moderate"):
    """
    Calculate lifestyle score out of 100 based on:
    - Sleep duration (optimal 7-9 hours) -> 35 pts max
    - Daily exercise (optimal 30-60+ mins) -> 35 pts max
    - Baseline daily activity level -> 30 pts max
    """
    score = 0

    # 1. Sleep scoring (35 pts max)
    if 7.0 <= sleep_hours <= 9.0:
        score += 35
    elif 6.0 <= sleep_hours < 7.0 or 9.0 < sleep_hours <= 10.0:
        score += 25
    elif 5.0 <= sleep_hours < 6.0:
        score += 15
    else:
        score += 10

    # 2. Exercise scoring (35 pts max)
    if exercise_minutes >= 45:
        score += 35
    elif exercise_minutes >= 30:
        score += 28
    elif exercise_minutes >= 15:
        score += 20
    elif exercise_minutes > 0:
        score += 12
    else:
        score += 5

    # 3. Activity level scoring (30 pts max)
    activity_map = {
        "active": 30,
        "moderate": 24,
        "light": 16,
        "sedentary": 8
    }
    score += activity_map.get(activity_level.lower().strip(), 18)

    return min(max(score, 0), 100)

def get_lifestyle_category(score):
    if score >= 85:
        return "Optimal Vitality"
    elif score >= 70:
        return "Strong Foundation"
    elif score >= 50:
        return "Building Consistency"
    else:
        return "Needs Attention"

def get_condition_rules(condition_name):
    """Clinical dietary & lifestyle guidelines based on condition"""
    c = condition_name.lower().strip()

    if "diabetes" in c or "blood sugar" in c:
        return {
            "name": "Diabetes / Glucose Regulation",
            "nutrition": [
                "Prioritize low glycemic index (GI) carbohydrates like oats, quinoa, lentils, and non-starchy vegetables.",
                "Pair carbohydrates with dietary fiber, lean proteins, or healthy fats to stabilize insulin response.",
                "Limit sugary beverages, refined flour, desserts, and ultra-processed snacks.",
                "Distribute carbohydrate intake evenly across 3-4 structured meals rather than heavy single servings."
            ],
            "activity": [
                "Engage in post-meal 10-15 minute gentle walking to facilitate glucose clearance.",
                "Incorporate moderate resistance training 2-3 times weekly to enhance cellular insulin sensitivity."
            ],
            "monitoring": [
                "Track fasting blood glucose and postprandial levels per your physician's guidance.",
                "Monitor HbA1c levels every 3-6 months."
            ]
        }
    elif "hypertension" in c or "blood pressure" in c or "bp" in c:
        return {
            "name": "Hypertension / Blood Pressure Management",
            "nutrition": [
                "Follow a DASH-style nutrition pattern emphasizing potassium-rich fruits, leafy greens, and vegetables.",
                "Reduce dietary sodium (< 2,000 mg/day) by minimizing processed meats, canned soups, and salty sauces.",
                "Incorporate magnesium and calcium sources like pumpkin seeds, almonds, and low-fat dairy or fortified plant milk.",
                "Emphasize omega-3 fatty acids from walnuts, flaxseeds, salmon, or chia seeds for vascular elasticity."
            ],
            "activity": [
                "Aim for 150 minutes per week of moderate aerobic exercise (brisk walking, cycling, swimming).",
                "Practice daily deep breathing exercises or mindfulness to downregulate sympathetic nervous tension."
            ],
            "monitoring": [
                "Log blood pressure twice weekly at the same time of day.",
                "Consult your doctor before initiating strenuous high-intensity interval training."
            ]
        }
    elif "thyroid" in c or "hypothyroid" in c or "hyperthyroid" in c:
        return {
            "name": "Thyroid Health & Metabolic Balance",
            "nutrition": [
                "Ensure adequate selenium and zinc intake from Brazil nuts, pumpkin seeds, eggs, and legumes.",
                "Avoid extreme crash dieting which can suppress thyroid hormone conversion (T4 to T3).",
                "Ensure sufficient iodine from iodized salt or seafood, while avoiding unprescribed megadoses.",
                "If taking thyroid medication (e.g. Levothyroxine), take it on an empty stomach with water 30-60 mins before eating."
            ],
            "activity": [
                "Balance strength workouts with adequate rest intervals to support recovery and avoid adrenal fatigue.",
                "Prioritize restorative sleep to optimize endocrine regulation."
            ],
            "monitoring": [
                "Monitor TSH, Free T3, and Free T4 annually or per physician protocol.",
                "Track energy, cold sensitivity, and digestion patterns."
            ]
        }
    elif "pcos" in c or "pcod" in c:
        return {
            "name": "PCOS / Hormonal & Metabolic Balance",
            "nutrition": [
                "Focus on anti-inflammatory, whole-food nutrition with a higher protein-to-carb ratio.",
                "Choose complex whole grains and rich fiber sources to manage insulin resistance.",
                "Include healthy fats (avocados, extra virgin olive oil, nuts) to support steroid hormone synthesis.",
                "Limit high-fructose corn syrup, refined sugar, and inflammatory trans fats."
            ],
            "activity": [
                "Combine progressive resistance training with steady-state cardio to improve insulin receptor sensitivity.",
                "Incorporate stress-reducing activities like yoga or nature walks to manage cortisol."
            ],
            "monitoring": [
                "Track menstrual regularity, skin changes, and energy levels alongside weekly body measurements."
            ]
        }
    elif "fatty liver" in c or "cholesterol" in c or "lipid" in c:
        return {
            "name": "Cardiometabolic & Liver Health",
            "nutrition": [
                "Adopt Mediterranean dietary principles rich in extra virgin olive oil, colorful vegetables, and soluble fiber.",
                "Eliminate sugar-sweetened beverages and minimize alcohol consumption.",
                "Increase soluble fiber from oats, beans, chia seeds, and berries to bind excess cholesterol in the digestive tract.",
                "Favor lean proteins (fish, skinless poultry, legumes, tofu) over fatty processed meats."
            ],
            "activity": [
                "Aim for 30 minutes of brisk physical activity 5 days a week to reduce hepatic fat accumulation.",
                "Combine cardio with moderate full-body strength exercises."
            ],
            "monitoring": [
                "Check lipid panel (Total Cholesterol, LDL, HDL, Triglycerides) and liver enzymes periodically."
            ]
        }
    elif "tb" in c or "tuberculosis" in c:
        return {
            "name": "TB Recovery & Immune Support",
            "nutrition": [
                "Consume high-protein, calorie-dense nutrient-rich meals to counteract catabolic tissue loss.",
                "Include diverse micronutrients, vitamins A, C, D, E, and B-complex for cellular tissue repair.",
                "Maintain optimal hydration (minimum 2.5 - 3.0 liters daily) with water, clear broths, and fresh soups."
            ],
            "activity": [
                "Prioritize abundant physical rest and restorative sleep during active treatment phases.",
                "Resume light mobility and walking only under medical guidance."
            ],
            "monitoring": [
                "Strictly adhere to prescribed medication courses without missing doses."
            ]
        }
    else:
        # Default / General Health
        return {
            "name": "General Vitality & Preventative Health",
            "nutrition": [
                "Build balanced meals centered around whole foods: 1/2 plate vegetables & fruits, 1/4 plate lean protein, 1/4 plate complex carbs.",
                "Prioritize mindful eating, chew thoroughly, and hydrate steadily between meals.",
                "Limit ultra-processed convenience foods, excess sodium, and added sugars."
            ],
            "activity": [
                "Aim for at least 150 minutes of moderate aerobic activity and 2 strength-training sessions weekly.",
                "Break up sedentary desk hours with 3-minute walking or stretching breaks."
            ],
            "monitoring": [
                "Maintain annual preventative health check-ups and routine blood panels."
            ]
        }

def get_age_guidelines(age):
    """Age-specific metabolic & physiological guidance"""
    if age < 18:
        return {
            "focus": "Growth, Bone Mineralization & Developmental Energy",
            "guideline": "Ensure adequate calcium, vitamin D, iron, and consistent balanced caloric intake to support growth without restrictive calorie cutting."
        }
    elif age < 40:
        return {
            "focus": "Metabolic Peak, Habit Foundation & Muscle Preservation",
            "guideline": "Focus on consistent daily protein distribution, sustainable daily physical activity, and stress & sleep optimization."
        }
    elif age < 60:
        return {
            "focus": "Cardiovascular Integrity, Muscle Mass & Joint Health",
            "guideline": "Prioritize resistance training to prevent sarcopenia, emphasize anti-inflammatory omega-3s, and maintain blood pressure vigilance."
        }
    else:
        return {
            "focus": "Bone Density, Mobility, Lean Muscle & Hydration Vigilance",
            "guideline": "Focus on high-quality easily digestible protein (1.2-1.5g/kg), balance and resistance workouts, and proactive hydration."
        }

def process_health_assessment(age, gender, height_cm, weight_kg, activity_level, sleep_hours, exercise_minutes, condition="none", goals="general-health"):
    """
    Full comprehensive assessment processing pipeline.
    """
    bmi = calculate_bmi(weight_kg, height_cm)
    bmi_category = get_bmi_category(bmi)
    ideal_weight = get_ideal_weight_range(height_cm)
    gauge_percent = get_bmi_gauge_percent(bmi)
    lifestyle_score = calculate_lifestyle_score(sleep_hours, exercise_minutes, activity_level)
    lifestyle_category = get_lifestyle_category(lifestyle_score)
    condition_guidance = get_condition_rules(condition)
    age_guidance = get_age_guidelines(age)

    return {
        "bmi": bmi,
        "bmi_category": bmi_category,
        "ideal_weight_range": ideal_weight,
        "gauge_percent": gauge_percent,
        "lifestyle_score": lifestyle_score,
        "lifestyle_category": lifestyle_category,
        "condition_guidance": condition_guidance,
        "age_guidance": age_guidance,
        "exercise_hours": round(exercise_minutes / 60.0, 2)
    }
