/**
 * 4-Phase Onboarding & Health Assessment Controller
 */
let currentPhase = 1;
const totalPhases = 4;

const onboardingState = {
  age: 28,
  gender: "male",
  height_cm: 175,
  weight_kg: 72,
  activity_level: "moderate",
  sleep_hours: 7.5,
  exercise_minutes: 45,
  goal: "weight-loss",
  cuisine: "gujarati",
  dietary_preferences: ["Vegetarian"],
  condition: "none",
  custom_condition: ""
};

document.addEventListener("DOMContentLoaded", () => {
  setupGoalSelection();
  setupDietaryAndConditionSelection();
  setupNavigationButtons();
  setupLiveMetricListeners();
});

function setupGoalSelection() {
  const goalCards = document.querySelectorAll(".goal-card-option");
  goalCards.forEach(card => {
    card.addEventListener("click", () => {
      goalCards.forEach(c => c.classList.remove("selected"));
      card.classList.add("selected");
      onboardingState.goal = card.dataset.goal;
    });
  });
}

function setupDietaryAndConditionSelection() {
  const dietCheckboxes = document.querySelectorAll("input[name='dietary_pref']");
  dietCheckboxes.forEach(cb => {
    cb.addEventListener("change", () => {
      onboardingState.dietary_preferences = Array.from(dietCheckboxes)
        .filter(c => c.checked)
        .map(c => c.value);
    });
  });

  const cuisineSelect = document.getElementById("cuisine-select");
  if (cuisineSelect) {
    onboardingState.cuisine = cuisineSelect.value;
    cuisineSelect.addEventListener("change", () => {
      onboardingState.cuisine = cuisineSelect.value;
    });
  }

  const conditionSelect = document.getElementById("condition-select");
  const customConditionGroup = document.getElementById("custom-condition-group");
  const customConditionInput = document.getElementById("custom-condition");

  if (conditionSelect) {
    conditionSelect.addEventListener("change", () => {
      onboardingState.condition = conditionSelect.value;
      if (conditionSelect.value === "custom") {
        customConditionGroup.style.display = "flex";
      } else {
        customConditionGroup.style.display = "none";
      }
    });
  }

  if (customConditionInput) {
    customConditionInput.addEventListener("input", () => {
      onboardingState.custom_condition = customConditionInput.value.trim();
    });
  }
}

function setupLiveMetricListeners() {
  const heightInput = document.getElementById("height_cm");
  const weightInput = document.getElementById("weight_kg");
  const ageInput = document.getElementById("age");
  const sleepInput = document.getElementById("sleep_hours");
  const exerciseInput = document.getElementById("exercise_minutes");
  const activitySelect = document.getElementById("activity_level");
  const genderSelect = document.getElementById("gender");

  const syncValues = () => {
    if (ageInput && ageInput.value) onboardingState.age = parseInt(ageInput.value);
    if (heightInput && heightInput.value) onboardingState.height_cm = parseFloat(heightInput.value);
    if (weightInput && weightInput.value) onboardingState.weight_kg = parseFloat(weightInput.value);
    if (sleepInput && sleepInput.value) onboardingState.sleep_hours = parseFloat(sleepInput.value);
    if (exerciseInput && exerciseInput.value) onboardingState.exercise_minutes = parseInt(exerciseInput.value);
    if (activitySelect && activitySelect.value) onboardingState.activity_level = activitySelect.value;
    if (genderSelect && genderSelect.value) onboardingState.gender = genderSelect.value;
  };

  [heightInput, weightInput, ageInput, sleepInput, exerciseInput, activitySelect, genderSelect].forEach(el => {
    if (el) {
      el.addEventListener("input", syncValues);
      el.addEventListener("change", syncValues);
    }
  });
}

function setupNavigationButtons() {
  const prevBtn = document.getElementById("prev-btn");
  const nextBtn = document.getElementById("next-btn");
  const finishBtn = document.getElementById("finish-btn");

  if (prevBtn) {
    prevBtn.addEventListener("click", () => {
      if (currentPhase > 1) {
        currentPhase--;
        renderPhase();
      }
    });
  }

  if (nextBtn) {
    nextBtn.addEventListener("click", () => {
      if (validateCurrentPhase()) {
        if (currentPhase < totalPhases) {
          currentPhase++;
          renderPhase();
        }
      }
    });
  }

  if (finishBtn) {
    finishBtn.addEventListener("click", completeAssessment);
  }
}

function validateCurrentPhase() {
  if (currentPhase === 1) {
    const age = parseInt(document.getElementById("age").value);
    const height = parseFloat(document.getElementById("height_cm").value);
    const weight = parseFloat(document.getElementById("weight_kg").value);
    const sleep = parseFloat(document.getElementById("sleep_hours").value);
    const exercise = parseInt(document.getElementById("exercise_minutes").value);

    if (!age || age < 10 || age > 110) {
      SmartHealth.notify("Please enter a valid age (10 - 110)", "warning");
      return false;
    }
    if (!height || height < 80 || height > 250) {
      SmartHealth.notify("Please enter a valid height (80 - 250 cm)", "warning");
      return false;
    }
    if (!weight || weight < 20 || weight > 300) {
      SmartHealth.notify("Please enter a valid weight (20 - 300 kg)", "warning");
      return false;
    }
    if (isNaN(sleep) || sleep < 0 || sleep > 24) {
      SmartHealth.notify("Please enter sleep hours (0 - 24)", "warning");
      return false;
    }
    if (isNaN(exercise) || exercise < 0 || exercise > 600) {
      SmartHealth.notify("Please enter daily exercise minutes (0 - 600)", "warning");
      return false;
    }
    return true;
  }
  return true;
}

function renderPhase() {
  // Update phase steps display
  for (let i = 1; i <= totalPhases; i++) {
    const stepEl = document.getElementById(`phase-step-${i}`);
    const nodeEl = document.getElementById(`phase-node-${i}`);
    if (stepEl) stepEl.classList.toggle("active", i === currentPhase);
    if (nodeEl) {
      nodeEl.classList.toggle("active", i === currentPhase);
      nodeEl.classList.toggle("done", i < currentPhase);
    }
  }

  // Update progress bar
  const progressFill = document.getElementById("step-progress-fill");
  if (progressFill) {
    progressFill.style.width = `${(currentPhase / totalPhases) * 100}%`;
  }

  // Update buttons
  const prevBtn = document.getElementById("prev-btn");
  const nextBtn = document.getElementById("next-btn");
  const finishBtn = document.getElementById("finish-btn");

  if (prevBtn) prevBtn.style.display = currentPhase === 1 ? "none" : "inline-flex";
  if (nextBtn) nextBtn.style.display = currentPhase === totalPhases ? "none" : "inline-flex";
  if (finishBtn) finishBtn.style.display = currentPhase === totalPhases ? "inline-flex" : "none";

  // If Phase 4, compute and display live preview
  if (currentPhase === 4) {
    computeLiveBaselinePreview();
  }
}

function computeLiveBaselinePreview() {
  const heightM = onboardingState.height_cm / 100.0;
  const bmi = (onboardingState.weight_kg / (heightM * heightM)).toFixed(1);
  
  let bmiCat = "Healthy Weight";
  let catColor = "green";
  if (bmi < 18.5) { bmiCat = "Underweight"; catColor = "blue"; }
  else if (bmi < 25) { bmiCat = "Healthy Weight"; catColor = "green"; }
  else if (bmi < 30) { bmiCat = "Overweight"; catColor = "yellow"; }
  else { bmiCat = "Obesity Range"; catColor = "red"; }

  // Lifestyle Score calculation
  let sleepPts = 35;
  if (onboardingState.sleep_hours < 6 || onboardingState.sleep_hours > 9.5) sleepPts = 20;
  let exPts = Math.min(Math.round(onboardingState.exercise_minutes / 45 * 35), 35);
  let actPts = onboardingState.activity_level === "active" ? 30 : onboardingState.activity_level === "moderate" ? 24 : 16;
  const lifestyleScore = Math.min(sleepPts + exPts + actPts, 100);

  // Daily water target
  const waterL = ((onboardingState.weight_kg * 35 + (onboardingState.exercise_minutes / 30 * 350)) / 1000).toFixed(1);

  // Update Preview UI Elements
  const previewScore = document.getElementById("preview-lifestyle-score");
  const previewBmi = document.getElementById("preview-bmi");
  const previewBmiCat = document.getElementById("preview-bmi-category");
  const previewWater = document.getElementById("preview-water");
  const previewCondition = document.getElementById("preview-condition-text");

  if (previewScore) previewScore.textContent = lifestyleScore;
  if (previewBmi) previewBmi.textContent = bmi;
  if (previewBmiCat) {
    previewBmiCat.textContent = bmiCat;
    previewBmiCat.className = `badge badge-${catColor}`;
  }
  if (previewWater) previewWater.textContent = `${waterL} Liters`;

  const finalCond = onboardingState.condition === "custom" && onboardingState.custom_condition
    ? onboardingState.custom_condition
    : onboardingState.condition;

  if (previewCondition) {
    previewCondition.textContent = finalCond === "none" ? "General Preventative Health" : finalCond;
  }
}

async function completeAssessment() {
  const finishBtn = document.getElementById("finish-btn");
  finishBtn.disabled = true;
  finishBtn.textContent = "Creating Your Plan...";

  const finalCondition = onboardingState.condition === "custom" && onboardingState.custom_condition
    ? onboardingState.custom_condition
    : onboardingState.condition;

  const payload = {
    age: onboardingState.age,
    gender: onboardingState.gender,
    height_cm: onboardingState.height_cm,
    weight_kg: onboardingState.weight_kg,
    activity_level: onboardingState.activity_level,
    sleep_hours: onboardingState.sleep_hours,
    exercise_minutes: onboardingState.exercise_minutes,
    goal: onboardingState.goal,
    cuisine: onboardingState.cuisine,
    dietary_preferences: onboardingState.dietary_preferences,
    condition: finalCondition
  };

  try {
    const data = await SmartHealth.request("/api/health/assessment", {
      method: "POST",
      body: payload
    });

    // Also auto-generate initial tailored diet plan
    await SmartHealth.request("/api/ai/generate-diet-plan", {
      method: "POST",
      body: {
        condition: finalCondition,
        goal: onboardingState.goal,
        cuisine: onboardingState.cuisine,
        dietary_preferences: onboardingState.dietary_preferences
      }
    }).catch(() => {});

    SmartHealth.notify("Health baseline & tailored diet plan established!", "success");
    setTimeout(() => {
      window.location.href = "/dashboard";
    }, 1000);
  } catch (err) {
    SmartHealth.notify(err.message || "Could not save baseline. Please try again.", "error");
    finishBtn.disabled = false;
    finishBtn.textContent = "Complete Setup ↗";
  }
}
