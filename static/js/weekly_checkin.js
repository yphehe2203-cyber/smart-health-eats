/**
 * Weekly Check-in & Body Evolution Controller
 */
document.addEventListener("DOMContentLoaded", () => {
  setupSliderListener();
  setupCheckinForm();
  loadLatestTransformation();
});

function setupSliderListener() {
  const slider = document.getElementById("energy_level");
  const badge = document.getElementById("energy-val-badge");
  if (slider && badge) {
    slider.addEventListener("input", () => {
      badge.textContent = `${slider.value}/10`;
    });
  }
}

async function loadLatestTransformation() {
  try {
    const data = await SmartHealth.request("/api/evolution/transformation");
    if (data && data.transformation && data.transformation.evolution) {
      renderTransformationCard(data.transformation);
    }
  } catch (err) {
    console.error("Error loading latest transformation:", err);
  }
}

function setupCheckinForm() {
  const form = document.getElementById("weekly-checkin-form");
  const submitBtn = document.getElementById("checkin-submit-btn");

  if (form) {
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      submitBtn.disabled = true;
      submitBtn.textContent = "Analyzing Body Transformation...";

      const payload = {
        weight_kg: parseFloat(document.getElementById("checkin-weight").value),
        sleep_hours: parseFloat(document.getElementById("checkin-sleep").value),
        exercise_minutes: parseInt(document.getElementById("checkin-exercise").value),
        activity_level: document.getElementById("checkin-activity").value,
        energy_level: parseInt(document.getElementById("energy_level").value),
        symptoms: document.getElementById("checkin-symptoms").value.trim(),
        notes: document.getElementById("checkin-notes").value.trim()
      };

      try {
        const res = await SmartHealth.request("/api/evolution/checkin", {
          method: "POST",
          body: payload
        });

        SmartHealth.notify("Weekly check-in logged! Review your body transformation results below.", "success");
        
        // Reload transformation data
        const transformData = await SmartHealth.request("/api/evolution/transformation");
        if (transformData && transformData.transformation) {
          renderTransformationCard(transformData.transformation);
        }

        submitBtn.disabled = false;
        submitBtn.textContent = "Submit Weekly Check-In ↗";
      } catch (err) {
        SmartHealth.notify(err.message || "Failed to log check-in", "error");
        submitBtn.disabled = false;
        submitBtn.textContent = "Submit Weekly Check-In ↗";
      }
    });
  }
}

function renderTransformationCard(data) {
  const resultContainer = document.getElementById("transformation-results-panel");
  if (!resultContainer) return;

  const evolution = data.evolution || {};
  const baseline = data.baseline || {};
  const latest = data.latest || {};

  resultContainer.style.display = "block";

  // Delta Values
  const dWeight = evolution.delta_weight_base || 0;
  const dBmi = evolution.delta_bmi_base || 0;
  const dScore = evolution.delta_score_base || 0;

  const weightDeltaEl = document.getElementById("delta-weight-display");
  const bmiDeltaEl = document.getElementById("delta-bmi-display");
  const scoreDeltaEl = document.getElementById("delta-score-display");

  if (weightDeltaEl) {
    const sign = dWeight > 0 ? "+" : "";
    weightDeltaEl.textContent = `${sign}${dWeight} kg`;
    weightDeltaEl.className = `delta-val ${dWeight <= 0 ? "" : "blue"}`;
  }

  if (bmiDeltaEl) {
    const sign = dBmi > 0 ? "+" : "";
    bmiDeltaEl.textContent = `${sign}${dBmi} pts`;
  }

  if (scoreDeltaEl) {
    const sign = dScore > 0 ? "+" : "";
    scoreDeltaEl.textContent = `${sign}${dScore} pts`;
  }

  // Narrative List
  const narrativeContainer = document.getElementById("evolution-narrative-container");
  if (narrativeContainer && evolution.evolution_summary) {
    narrativeContainer.innerHTML = evolution.evolution_summary.map(item => {
      let formatted = item
        .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>")
        .replace(/\*(.*?)\*/g, "<em>$1</em>");
      return `<div class="narrative-item"><div>${formatted}</div></div>`;
    }).join("");
  }

  // AI Calibration Tips
  const calibrationContainer = document.getElementById("ai-calibration-container");
  if (calibrationContainer && evolution.calibration_advice) {
    calibrationContainer.innerHTML = evolution.calibration_advice.map(tip => {
      let formatted = tip.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>");
      return `<div class="calibration-item">${formatted}</div>`;
    }).join("");
  }

  // Comparison Table
  const tableBody = document.getElementById("comparison-table-body");
  if (tableBody) {
    tableBody.innerHTML = `
      <tr>
        <td><strong>Weight (kg)</strong></td>
        <td>${baseline.weight_kg || "--"} kg</td>
        <td>${latest.weight_kg || "--"} kg</td>
        <td><strong>${dWeight > 0 ? "+" : ""}${dWeight} kg</strong></td>
      </tr>
      <tr>
        <td><strong>BMI</strong></td>
        <td>${baseline.bmi ? baseline.bmi.toFixed(1) : "--"}</td>
        <td>${latest.bmi ? latest.bmi.toFixed(1) : "--"}</td>
        <td><strong>${dBmi > 0 ? "+" : ""}${dBmi}</strong></td>
      </tr>
      <tr>
        <td><strong>Lifestyle Score</strong></td>
        <td>${baseline.lifestyle_score || "--"}/100</td>
        <td>${latest.lifestyle_score || "--"}/100</td>
        <td><strong>${dScore > 0 ? "+" : ""}${dScore} pts</strong></td>
      </tr>
      <tr>
        <td><strong>Daily Sleep</strong></td>
        <td>${baseline.sleep_hours || "--"} hrs</td>
        <td>${latest.sleep_hours || "--"} hrs</td>
        <td><strong>${(latest.sleep_hours - baseline.sleep_hours).toFixed(1)} hrs</strong></td>
      </tr>
    `;
  }
}
