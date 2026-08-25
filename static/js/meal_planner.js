/**
 * 7-Day Indian & Gujarati Meal Planner Controller
 */
let currentDay = 1;
let currentCuisine = "gujarati";
let weekPlanData = [];

document.addEventListener("DOMContentLoaded", () => {
  setupDayPills();
  setupCuisineChips();
  loadWeekPlan();
});

function setupDayPills() {
  const pills = document.querySelectorAll(".day-pill-btn");
  pills.forEach(pill => {
    pill.addEventListener("click", () => {
      pills.forEach(p => p.classList.remove("active"));
      pill.classList.add("active");
      currentDay = parseInt(pill.dataset.day);
      renderSelectedDay();
    });
  });
}

function setupCuisineChips() {
  const chips = document.querySelectorAll(".cuisine-chip");
  chips.forEach(chip => {
    chip.addEventListener("click", () => {
      chips.forEach(c => c.classList.remove("active"));
      chip.classList.add("active");
      currentCuisine = chip.dataset.cuisine;
      loadWeekPlan();
    });
  });
}

async function loadWeekPlan() {
  const container = document.getElementById("planner-meals-container");
  if (container) {
    container.innerHTML = `<div style="text-align: center; padding: 40px; color: var(--text-muted);">
      <div style="font-size: 28px; margin-bottom: 8px;">⏳</div>
      Loading your personalized ${currentCuisine.replace('_', ' ')} meal schedule...
    </div>`;
  }

  try {
    const res = await SmartHealth.request(`/api/meals/week-plan?cuisine=${currentCuisine}`);
    weekPlanData = res.week_plan || [];
    renderSelectedDay();
  } catch (err) {
    console.error("Failed to load week plan:", err);
    if (container) {
      container.innerHTML = `<div style="text-align: center; padding: 40px; color: #ef4444;">
        Failed to load meal plan. Please refresh or try again.
      </div>`;
    }
  }
}

function renderSelectedDay() {
  const dayPlan = weekPlanData.find(d => d.day_number === currentDay) || weekPlanData[0];
  if (!dayPlan) return;

  // Update Day Header Card
  const dayBadge = document.getElementById("selected-day-badge");
  const cuisineBadge = document.getElementById("selected-cuisine-badge");
  const dayTitle = document.getElementById("day-title-text");
  const daySummary = document.getElementById("day-summary-text");
  const dayCals = document.getElementById("day-total-cals");
  const dayMacros = document.getElementById("day-macro-summary");

  if (dayBadge) dayBadge.textContent = `DAY ${dayPlan.day_number} (${dayPlan.day_name.toUpperCase()})`;
  if (cuisineBadge) cuisineBadge.textContent = dayPlan.cuisine.toUpperCase();
  if (dayTitle) dayTitle.textContent = `${dayPlan.day_name}'s Home Nutrition Rhythm`;
  if (daySummary) daySummary.textContent = dayPlan.summary || "Wholesome, home-cooked Indian meals matching your health target.";
  
  if (dayPlan.targets) {
    if (dayCals) dayCals.textContent = `${dayPlan.targets.daily_calories} kcal`;
    if (dayMacros) dayMacros.textContent = `${dayPlan.targets.protein_g}g Protein • ${dayPlan.targets.carbs_g}g Carbs • ${dayPlan.targets.fats_g}g Fats`;
  }

  // Render Meals
  const container = document.getElementById("planner-meals-container");
  if (!container) return;

  const mealIcons = {
    "Breakfast": "🥣",
    "Mid-Morning": "🍎",
    "Mid-Morning Refresh": "🍎",
    "Lunch": "🍱",
    "Evening Snack": "☕",
    "Dinner": "🍲",
    "Bedtime": "🍵",
    "Bedtime Recovery": "🍵",
    "Bedtime Drink": "🍵"
  };

  const badgeColors = {
    "Breakfast": "teal",
    "Mid-Morning": "green",
    "Mid-Morning Refresh": "green",
    "Lunch": "blue",
    "Evening Snack": "yellow",
    "Dinner": "orange",
    "Bedtime": "purple",
    "Bedtime Recovery": "purple",
    "Bedtime Drink": "purple"
  };

  container.innerHTML = (dayPlan.meals || []).map(m => {
    const icon = mealIcons[m.meal] || "🍽️";
    const bColor = badgeColors[m.meal] || "teal";
    const ingList = (m.ingredients || []).slice(0, 4).join(" • ");

    return `
      <article class="meal-card-rich">
        <div class="stat-icon-wrap ${bColor}" style="width: 52px; height: 52px; font-size: 24px;">
          ${icon}
        </div>
        <div>
          <span class="badge badge-${bColor} meal-type-badge">${m.meal.toUpperCase()} • ${m.time}</span>
          <h3 style="font-size: 18px; font-weight: 800; color: var(--text-main); margin: 4px 0 6px;">
            ${m.name}
          </h3>
          <p style="font-size: 13px; color: var(--text-muted); line-height: 1.5; margin-bottom: 8px;">
            ${m.description}
          </p>
          <div style="font-size: 12px; color: #64748b;">
            <strong>Ingredients:</strong> ${ingList}
          </div>
          <div class="macro-pill-wrap">
            <span class="macro-pill p">🥩 ${m.protein_g}g Protein</span>
            <span class="macro-pill c">🌾 ${m.carbs_g}g Carbs</span>
            <span class="macro-pill f">🥑 ${m.fats_g}g Fats</span>
          </div>
        </div>
        <div style="text-align: right; min-width: 140px; display: flex; flex-direction: column; align-items: flex-end; gap: 8px;">
          <div>
            <strong style="font-size: 20px; color: var(--primary); font-weight: 800;">${m.calories} kcal</strong>
          </div>
          <button class="btn btn-outline btn-sm" onclick="viewRecipe('${escapeForHtml(m.dish || m.name)}')">
            👨‍🍳 View Recipe
          </button>
        </div>
      </article>
    `;
  }).join("");
}

async function viewRecipe(dishName) {
  try {
    const res = await SmartHealth.request(`/api/meals/recipe?dish=${encodeURIComponent(dishName)}`);
    const rec = res.recipe;
    if (!rec) return;

    document.getElementById("modal-recipe-title").textContent = rec.name;
    document.getElementById("modal-recipe-meta").textContent = `⏱ Prep: ${rec.prep_time} | Cook: ${rec.cook_time} | Servings: ${rec.servings}`;
    
    const ingEl = document.getElementById("modal-ingredients-list");
    ingEl.innerHTML = (rec.ingredients || []).map(i => `<li>${i}</li>`).join("");

    const stepsEl = document.getElementById("modal-steps-list");
    stepsEl.innerHTML = (rec.steps || []).map(s => `<li>${s}</li>`).join("");

    const tipEl = document.getElementById("modal-dietitian-tip");
    tipEl.textContent = rec.dietitian_tip || "Using whole spices and minimal oil ensures rich bioavailability.";

    document.getElementById("recipe-modal").classList.add("active");
  } catch (err) {
    SmartHealth.notify("Could not fetch recipe details.", "error");
  }
}

function closeRecipeModal() {
  document.getElementById("recipe-modal").classList.remove("active");
}

function escapeForHtml(str) {
  return (str || "").replace(/'/g, "\\'");
}
