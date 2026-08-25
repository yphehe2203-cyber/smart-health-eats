"""
Evolution Engine: Weekly Health Check-in, Body Transformation Tracking,
and Delta Progression Analytics after Following Diet Plans.
"""
import math
from backend.health_engine import calculate_bmi, get_bmi_category, calculate_lifestyle_score, get_lifestyle_category

def process_weekly_checkin(current_data, previous_record=None, baseline_record=None):
    """
    Analyzes a new weekly health check-in, computes deltas against previous check-in
    and Day 1 baseline, and generates a personalized body evolution readout.
    """
    weight = float(current_data["weight_kg"])
    height = float(current_data["height_cm"])
    sleep = float(current_data["sleep_hours"])
    exercise = int(current_data["exercise_minutes"])
    activity = str(current_data.get("activity_level", "moderate"))
    energy_level = int(current_data.get("energy_level", 7))
    symptoms = str(current_data.get("symptoms", "")).strip()
    notes = str(current_data.get("notes", "")).strip()

    # Calculate new vital metrics
    bmi = calculate_bmi(weight, height)
    bmi_category = get_bmi_category(bmi)
    lifestyle_score = calculate_lifestyle_score(sleep, exercise, activity)
    lifestyle_cat = get_lifestyle_category(lifestyle_score)

    # Calculate Deltas
    delta_weight_prev = 0.0
    delta_bmi_prev = 0.0
    delta_score_prev = 0

    delta_weight_base = 0.0
    delta_bmi_base = 0.0
    delta_score_base = 0

    if previous_record:
        prev_w = float(previous_record["weight_kg"])
        prev_bmi = float(previous_record["bmi"])
        prev_score = int(previous_record["lifestyle_score"])
        delta_weight_prev = round(weight - prev_w, 2)
        delta_bmi_prev = round(bmi - prev_bmi, 2)
        delta_score_prev = lifestyle_score - prev_score

    if baseline_record:
        base_w = float(baseline_record["weight_kg"])
        base_bmi = float(baseline_record["bmi"])
        base_score = int(baseline_record["lifestyle_score"])
        delta_weight_base = round(weight - base_w, 2)
        delta_bmi_base = round(bmi - base_bmi, 2)
        delta_score_base = lifestyle_score - base_score
    else:
        delta_weight_base = delta_weight_prev
        delta_bmi_base = delta_bmi_prev
        delta_score_base = delta_score_prev

    # Generate Human-Readable Body Transformation Report
    evolution_summary = generate_evolution_narrative(
        current_data,
        delta_weight_base,
        delta_bmi_base,
        delta_score_base,
        delta_weight_prev,
        delta_bmi_prev,
        delta_score_prev,
        energy_level,
        symptoms
    )

    # Generate AI Calibration Advice
    calibration_advice = generate_ai_diet_calibration(
        current_data,
        delta_weight_base,
        delta_score_base,
        lifestyle_score
    )

    return {
        "weight_kg": weight,
        "bmi": bmi,
        "bmi_category": bmi_category,
        "lifestyle_score": lifestyle_score,
        "lifestyle_category": lifestyle_cat,
        "exercise_hours": round(exercise / 60.0, 2),
        "energy_level": energy_level,
        "delta_weight_prev": delta_weight_prev,
        "delta_bmi_prev": delta_bmi_prev,
        "delta_score_prev": delta_score_prev,
        "delta_weight_base": delta_weight_base,
        "delta_bmi_base": delta_bmi_base,
        "delta_score_base": delta_score_base,
        "evolution_summary": evolution_summary,
        "calibration_advice": calibration_advice
    }

def generate_evolution_narrative(current_data, d_w_base, d_bmi_base, d_s_base, d_w_prev, d_bmi_prev, d_s_prev, energy, symptoms):
    """
    Constructs an encouraging, insightful medical and lifestyle transformation summary.
    """
    goal = str(current_data.get("goal") or current_data.get("health_goals", "health")).lower()
    items = []

    # Weight and BMI changes
    if d_w_base < 0:
        items.append(f"📉 **Weight & Body Composition:** You are down **{abs(d_w_base)} kg** ({abs(d_bmi_base)} BMI points) since starting your diet plan! Your metabolic consistency is showing clear physical results.")
    elif d_w_base > 0:
        if "muscle" in goal or "bulk" in goal:
            items.append(f"💪 **Lean Tissue & Mass:** You have gained **+{d_w_base} kg** since your initial baseline, indicating positive anabolic momentum toward your muscle building target.")
        else:
            items.append(f"⚖️ **Weight Modulation:** Your weight reflects a slight **+{d_w_base} kg** change. This can often be temporary water retention or digestive glycogen storage.")
    else:
        items.append("⚖️ **Weight Stability:** Your body weight is maintaining perfectly steady, indicating ideal metabolic equilibrium.")

    # Lifestyle Momentum
    if d_s_base > 0:
        items.append(f"⚡ **Lifestyle & Habit Score:** Your overall vitality score is up by **+{d_s_base} points**, powered by consistent sleep and daily physical activity.")
    elif d_s_base < 0:
        items.append(f"🔄 **Lifestyle Rhythm:** Your lifestyle score dipped by **{abs(d_s_base)} points** this week. Prioritizing 30 minutes earlier bedtime will quickly restore your score.")
    else:
        items.append("✨ **Consistent Rhythm:** You have sustained a rock-solid lifestyle rhythm across your check-ins.")

    # Energy & Symptoms
    if energy >= 8:
        items.append(f"🌟 **High Energy Rating ({energy}/10):** Your cells are converting your macronutrients efficiently into steady ATP energy without afternoon fatigue crashes.")
    elif energy >= 6:
        items.append(f"🔋 **Moderate Energy ({energy}/10):** Solid daily stamina. Increasing your mid-afternoon water intake can provide an extra boost.")
    else:
        items.append(f"😴 **Fatigue Notice ({energy}/10):** Low energy detected. Let's ensure you are hitting your full complex carbohydrate and hydration targets.")

    if symptoms:
        items.append(f"🩺 **Reported Symptom Updates:** Noted: *'{symptoms}'*. We have adjusted your upcoming meal suggestions to soothe these sensations.")

    return items

def generate_ai_diet_calibration(current_data, d_w_base, d_s_base, current_score):
    """
    Generates intelligent diet tweaks based on body response.
    """
    goal = str(current_data.get("goal") or current_data.get("health_goals", "general-health")).lower()
    tips = []

    if "weight-loss" in goal or "lose" in goal:
        if d_w_base <= -1.5:
            tips.append("🎯 **Caloric Rate:** Excellent pace of fat loss. Keep daily calories exactly where they are; avoid aggressive further cuts to protect thyroid hormone function.")
            tips.append("💧 **Hydration Reminder:** Keep water intake at or above your target (approx 2.5-3.0L) to facilitate metabolic byproduct clearance.")
        elif d_w_base >= 0:
            tips.append("🔍 **Diet Calibration:** If progress has stalled, try reducing cooking oils by 1 teaspoon per meal and increasing dietary fiber at lunch by adding 1 cup of green leafy vegetables.")
            tips.append("🚶 **NEAT Step Boost:** Add an extra 1,500 daily steps (about 15 minutes of gentle walking) to elevate daily energy expenditure smoothly.")
        else:
            tips.append("✅ **On Track:** Steady progress! Focus on hitting your daily protein target to maximize satiety.")
    elif "muscle" in goal or "bulk" in goal:
        tips.append("🥩 **Protein Timing:** Distribute your protein target evenly into 4 meals of 30-40g each to stimulate muscle protein synthesis around the clock.")
        tips.append("⚡ **Carb Loading:** Consume 40% of your daily carbs in the 2 hours surrounding your workout.")
    else:
        tips.append("🥗 **Micronutrient Diversity:** Incorporate at least 3 different colors of fruits and vegetables onto your plate daily.")
        tips.append("🧘 **Stress & Digestion:** Chew each bite thoroughly and avoid eating meals while multitasking or on digital screens.")

    return tips
