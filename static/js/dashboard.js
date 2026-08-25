/**
 * Dashboard Controller: Live Stats, Macro Rings, Water Logger & Health Gauge
 */
document.addEventListener("DOMContentLoaded", () => {
  loadDashboardData();
  setupWaterTracker();
  setupLogoutHandler();
});

let currentWaterGlasses = SmartHealth.Storage.get("today_water_logged", 4);
let maxWaterGlasses = 11;

async function loadDashboardData() {
  try {
    const summary = await SmartHealth.request("/api/stats/dashboard-summary");
    renderDashboardStats(summary);
  } catch (err) {
    console.error("Error loading dashboard summary:", err);
  }

  try {
    const planRes = await SmartHealth.request("/api/ai/active-diet-plan");
    if (planRes && planRes.diet_plan) {
      renderActiveDietPlan(planRes.diet_plan);
    }
  } catch (err) {
    console.error("Error loading active diet plan:", err);
  }
}

function renderDashboardStats(data) {
  const user = data.user || {};
  const assessment = data.latest_assessment || {};
  const targets = data.targets || {};

  // User Greeting
  const userNameEl = document.getElementById("greeting-user-name");
  const sidebarUserEl = document.getElementById("sidebar-user-name");
  const avatarEls = document.querySelectorAll(".user-avatar");

  if (userNameEl && user.name) userNameEl.textContent = user.name.split(" ")[0];
  if (sidebarUserEl && user.name) sidebarUserEl.textContent = user.name;
  
  if (user.name) {
    const initials = user.name.split(" ").map(n => n[0]).join("").toUpperCase().slice(0, 2);
    avatarEls.forEach(el => el.textContent = initials);
  }

  // Health Metrics
  if (assessment.bmi) {
    const bmiVal = document.getElementById("health-bmi");
    const bmiCat = document.getElementById("health-bmi-category");
    const bmiPin = document.getElementById("bmi-pointer-pin");

    if (bmiVal) SmartHealth.animateValue(bmiVal, 0, assessment.bmi);
    if (bmiCat) {
      bmiCat.textContent = assessment.bmi_category;
      let badgeClass = "badge-green";
      if (assessment.bmi < 18.5) badgeClass = "badge-blue";
      else if (assessment.bmi >= 30) badgeClass = "badge-red";
      else if (assessment.bmi >= 25) badgeClass = "badge-yellow";
      bmiCat.className = `badge ${badgeClass}`;
    }

    if (bmiPin) {
      // 15 BMI = 0%, 35 BMI = 100%
      const clamped = Math.max(15, Math.min(35, assessment.bmi));
      const pct = ((clamped - 15) / 20) * 100;
      bmiPin.style.left = `${pct}%`;
    }
  }

  // Lifestyle Score
  if (assessment.lifestyle_score !== undefined) {
    const scoreEl = document.getElementById("health-lifestyle-score");
    const scoreCatEl = document.getElementById("health-lifestyle-category");
    if (scoreEl) SmartHealth.animateValue(scoreEl, 0, assessment.lifestyle_score);
    if (scoreCatEl) scoreCatEl.textContent = assessment.lifestyle_category || "Healthy Rhythm";
  }

  // Sleep and Exercise
  const sleepEl = document.getElementById("health-sleep-hours");
  const exEl = document.getElementById("health-exercise-mins");
  if (sleepEl) sleepEl.textContent = assessment.sleep_hours || 7.5;
  if (exEl) exEl.textContent = assessment.exercise_minutes || 45;

  // Macronutrient Targets & Progress
  const dailyCalGoal = targets.daily_calories || 2000;
  const targetProt = targets.protein_g || 130;
  const targetCarbs = targets.carbs_g || 210;
  const targetFats = targets.fats_g || 65;

  maxWaterGlasses = targets.water_glasses || 11;
  const targetWaterL = targets.water_liters || 2.8;

  const calGoalEl = document.getElementById("cal-target-value");
  const calConsumedEl = document.getElementById("cal-consumed-value");
  if (calGoalEl) calGoalEl.textContent = dailyCalGoal.toLocaleString();
  
  // Simulated today consumed
  const consumedCals = Math.round(dailyCalGoal * 0.62);
  if (calConsumedEl) SmartHealth.animateValue(calConsumedEl, 0, consumedCals);

  // Calorie Ring SVG stroke-dashoffset (Circumference ~ 377 for r=60)
  const ring = document.getElementById("calorie-ring-progress");
  if (ring) {
    const pct = Math.min(consumedCals / dailyCalGoal, 1);
    const offset = 377 - (377 * pct);
    ring.style.strokeDashoffset = offset;
  }

  // Macro progress bars
  const protConsumed = Math.round(targetProt * 0.65);
  const carbsConsumed = Math.round(targetCarbs * 0.58);
  const fatsConsumed = Math.round(targetFats * 0.60);

  updateMacroBar("prot", protConsumed, targetProt);
  updateMacroBar("carbs", carbsConsumed, targetCarbs);
  updateMacroBar("fats", fatsConsumed, targetFats);

  // Update Water Target Text
  const waterTargetText = document.getElementById("water-target-liters");
  if (waterTargetText) waterTargetText.textContent = `${targetWaterL} L`;

  renderWaterGlasses();
}

function updateMacroBar(prefix, consumed, target) {
  const label = document.getElementById(`${prefix}-progress-text`);
  const fill = document.getElementById(`${prefix}-progress-fill`);
  if (label) label.textContent = `${consumed} / ${target}g`;
  if (fill) {
    const pct = Math.min((consumed / target) * 100, 100);
    fill.style.width = `${pct}%`;
  }
}

function setupWaterTracker() {
  const addWaterBtn = document.getElementById("add-water-btn");
  if (addWaterBtn) {
    addWaterBtn.addEventListener("click", () => {
      currentWaterGlasses = Math.min(currentWaterGlasses + 1, maxWaterGlasses + 4);
      SmartHealth.Storage.set("today_water_logged", currentWaterGlasses);
      renderWaterGlasses();
      SmartHealth.notify(`Logged +1 glass of water! (${currentWaterGlasses}/${maxWaterGlasses})`, "info");
    });
  }
}

function renderWaterGlasses() {
  const container = document.getElementById("water-glasses-container");
  const amountEl = document.getElementById("water-consumed-display");
  if (!container) return;

  container.innerHTML = "";
  for (let i = 1; i <= maxWaterGlasses; i++) {
    const glass = document.createElement("div");
    glass.className = `water-glass-icon ${i <= currentWaterGlasses ? "filled" : ""}`;
    glass.textContent = "💧";
    glass.title = `Glass ${i} (250ml)`;
    glass.addEventListener("click", () => {
      currentWaterGlasses = i;
      SmartHealth.Storage.set("today_water_logged", currentWaterGlasses);
      renderWaterGlasses();
    });
    container.appendChild(glass);
  }

  if (amountEl) {
    const consumedL = (currentWaterGlasses * 0.25).toFixed(1);
    amountEl.textContent = `${consumedL} L`;
  }
}

function renderActiveDietPlan(plan) {
  const banner = document.getElementById("active-diet-plan-banner");
  const titleEl = document.getElementById("active-plan-title");
  const descEl = document.getElementById("active-plan-desc");

  if (banner && titleEl && descEl) {
    titleEl.textContent = plan.title || "Custom Health Protocol";
    descEl.textContent = `Calibrated for ${plan.condition || "General Vitality"} • ${plan.targets.daily_calories} kcal/day`;
    banner.style.display = "flex";
  }

  // Render Meals
  if (plan.meals && plan.meals.length) {
    const mealsContainer = document.getElementById("today-meals-grid");
    if (mealsContainer) {
      mealsContainer.innerHTML = plan.meals.slice(0, 3).map(meal => `
        <article class="meal-card-item">
          <div class="meal-card-top">
            <span class="meal-card-type">${meal.meal}</span>
            <span class="meal-card-time">${meal.time}</span>
          </div>
          <div class="meal-card-body">
            <div>
              <h4>${meal.name}</h4>
              <p>${meal.description}</p>
            </div>
            <div class="meal-macro-pills">
              <span class="meal-pill">${meal.calories} kcal</span>
              <span class="meal-pill">${meal.protein_g}g Protein</span>
              <span class="meal-pill">${meal.carbs_g}g Carbs</span>
            </div>
          </div>
        </article>
      `).join("");
    }
  }
}

function setupLogoutHandler() {
  const logoutBtn = document.getElementById("logout-btn");
  if (logoutBtn) {
    logoutBtn.addEventListener("click", async () => {
      await SmartHealth.request("/api/auth/logout", { method: "POST" }).catch(() => {});
      SmartHealth.notify("Logged out successfully", "info");
      setTimeout(() => {
        window.location.href = "/login";
      }, 500);
    });
  }
}
