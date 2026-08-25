/**
 * Health History & Evolution Timeline Controller
 */
document.addEventListener("DOMContentLoaded", () => {
  loadHealthHistory();
});

async function loadHealthHistory() {
  try {
    const data = await SmartHealth.request("/api/health/history");
    const history = data.history || [];
    
    if (history.length === 0) {
      document.getElementById("history-empty-state").style.display = "block";
      document.getElementById("history-content-section").style.display = "none";
      return;
    }

    document.getElementById("history-empty-state").style.display = "none";
    document.getElementById("history-content-section").style.display = "block";

    renderHistorySummary(history);
    renderHistoryTable(history);
    renderTrendBars(history.slice().reverse());
  } catch (err) {
    console.error("Error loading health history:", err);
  }
}

function renderHistorySummary(history) {
  const latest = history[0];
  const baseline = history[history.length - 1];

  const bmiEl = document.getElementById("summary-latest-bmi");
  const bmiCatEl = document.getElementById("summary-bmi-cat");
  const scoreEl = document.getElementById("summary-latest-score");
  const scoreCatEl = document.getElementById("summary-score-cat");
  const totalWeightDeltaEl = document.getElementById("summary-weight-delta");
  const checkinCountEl = document.getElementById("summary-checkin-count");

  if (bmiEl) bmiEl.textContent = latest.bmi.toFixed(1);
  if (bmiCatEl) bmiCatEl.textContent = latest.bmi_category;
  if (scoreEl) scoreEl.textContent = `${latest.lifestyle_score}/100`;
  if (scoreCatEl) scoreCatEl.textContent = latest.lifestyle_category;
  if (checkinCountEl) checkinCountEl.textContent = `${history.length} Check-ins`;

  if (totalWeightDeltaEl) {
    const delta = (latest.weight_kg - baseline.weight_kg).toFixed(1);
    const sign = delta > 0 ? "+" : "";
    totalWeightDeltaEl.textContent = `${sign}${delta} kg`;
  }
}

function renderHistoryTable(history) {
  const tbody = document.getElementById("history-table-body");
  if (!tbody) return;

  tbody.innerHTML = history.map(rec => {
    const dateFormatted = SmartHealth.formatDate(rec.created_at);
    let typeBadge = `<span class="badge badge-teal">${rec.checkin_type || "Check-in"}</span>`;
    if (rec.checkin_type === "baseline") {
      typeBadge = `<span class="badge badge-purple">Baseline</span>`;
    } else if (rec.checkin_type === "weekly") {
      typeBadge = `<span class="badge badge-green">Week ${rec.week_number || ""}</span>`;
    }

    return `
      <tr>
        <td><strong>${dateFormatted}</strong></td>
        <td>${typeBadge}</td>
        <td><strong>${rec.weight_kg} kg</strong></td>
        <td><strong>${rec.bmi.toFixed(1)}</strong> <small class="badge badge-teal">${rec.bmi_category}</small></td>
        <td><strong>${rec.lifestyle_score}/100</strong></td>
        <td>${rec.sleep_hours} hrs</td>
        <td>${rec.exercise_minutes} mins</td>
        <td><em>${rec.symptoms || rec.notes || "Healthy rhythm"}</em></td>
      </tr>
    `;
  }).join("");
}

function renderTrendBars(history) {
  const container = document.getElementById("lifestyle-trend-bars");
  if (!container) return;

  container.innerHTML = history.map(rec => {
    const pct = Math.min((rec.lifestyle_score / 100) * 100, 100);
    const dateFormatted = SmartHealth.formatDate(rec.created_at);

    return `
      <div style="display: flex; align-items: center; gap: 14px; margin-bottom: 12px;">
        <span style="min-width: 90px; font-size: 12px; color: var(--text-muted);">${dateFormatted}</span>
        <div style="flex: 1; height: 12px; background: var(--bg-subtle); border-radius: 9999px; overflow: hidden;">
          <div style="width: ${pct}%; height: 100%; background: linear-gradient(90deg, #10b981, #087f73); border-radius: 9999px;"></div>
        </div>
        <strong style="min-width: 50px; font-size: 13px; color: var(--primary); text-align: right;">${rec.lifestyle_score}/100</strong>
      </div>
    `;
  }).join("");
}
