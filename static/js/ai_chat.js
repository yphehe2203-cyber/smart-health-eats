// SmartHealth Eats: AI Nutritionist Controller

document.addEventListener("DOMContentLoaded", () => {
  setupUserMini();
  setupChat();
  setupQuickPrompts();
  setupPlanSyncButtons();
  loadInitialPlan();
});

let chatHistory = [];
let currentDietPlan = null;

async function setupUserMini() {
  try {
    const data = await SmartHealth.request("/api/auth/me");
    if (data && data.user) {
      const nameEl = document.getElementById("sidebar-user-name");
      const emailEl = document.getElementById("sidebar-user-email");
      const avatarEl = document.getElementById("sidebar-user-avatar");

      if (nameEl) nameEl.textContent = data.user.name;
      if (emailEl) emailEl.textContent = data.user.email;
      if (avatarEl) {
        const initials = data.user.name.split(" ").map(n => n[0]).join("").toUpperCase().slice(0, 2);
        avatarEl.textContent = initials || "U";
      }
    }
  } catch (err) {
    appendMessage("assistant", "👋 **Please sign in first** to unlock personalized AI Nutritionist chat and save your diet plans: <a href=\"/login\" style=\"color: var(--primary); font-weight: 700; text-decoration: underline;\">Sign In or Create Free Account ↗</a>");
  }

  const logoutBtn = document.getElementById("sidebar-logout-btn");
  if (logoutBtn) {
    logoutBtn.addEventListener("click", async () => {
      await SmartHealth.request("/api/auth/logout", { method: "POST" });
      SmartHealth.storage.clear();
      window.location.href = "/login";
    });
  }
}

function setupChat() {
  const form = document.getElementById("ai-chat-form");
  const input = document.getElementById("ai-chat-input");

  if (!form || !input) return;

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const message = input.value.trim();
    if (!message) return;

    // Append user message to UI
    appendMessage("user", message);
    input.value = "";
    input.focus();

    // Append typing indicator
    const typingId = showTypingIndicator();

    try {
      const response = await SmartHealth.request("/api/ai/chat", {
        method: "POST",
        body: {
          message: message,
          history: chatHistory
        }
      });

      removeTypingIndicator(typingId);

      if (response && response.reply) {
        appendMessage("assistant", response.reply);
        chatHistory.push({ role: "user", text: message });
        chatHistory.push({ role: "assistant", text: response.reply });

        // If response generated or returned a diet plan, render it!
        if (response.has_plan && response.diet_plan) {
          currentDietPlan = response.diet_plan;
          renderDietPlan(response.diet_plan);
          SmartHealth.notify("New tailored diet plan generated!", "success");
        }
      }
    } catch (err) {
      removeTypingIndicator(typingId);
      const errMsg = (err && err.message) ? err.message : "";
      if (errMsg.toLowerCase().includes("authentication required") || errMsg.includes("401")) {
        appendMessage("assistant", "🔒 **Sign-in required:** Please <a href=\"/login\" style=\"color: var(--primary); font-weight: 700; text-decoration: underline;\">Sign In or Create a Free Account ↗</a> to chat with the WellPlate AI Nutritionist and save your personalized diet plans.");
        SmartHealth.notify("Please sign in to use the AI Nutritionist", "warning");
      } else {
        appendMessage("assistant", "I had trouble generating your response. Please verify your connection or try again.");
        SmartHealth.notify(errMsg || "Chat request failed", "error");
      }
    }
  });
}

function sendQuickPrompt(promptText) {
  const input = document.getElementById("ai-chat-input");
  const form = document.getElementById("ai-chat-form");
  if (input && form) {
    input.value = promptText;
    form.dispatchEvent(new Event("submit"));
  }
}

function setupQuickPrompts() {
  const quickPlanBtn = document.getElementById("btn-quick-plan");
  if (quickPlanBtn) {
    quickPlanBtn.addEventListener("click", () => {
      sendQuickPrompt("Please generate my complete tailored diet plan with exact macros and meal schedule");
    });
  }
}

function appendMessage(sender, text) {
  const container = document.getElementById("chat-messages-container");
  if (!container) return;

  const row = document.createElement("div");
  row.className = `message-row ${sender}`;

  if (sender === "assistant") {
    const avatar = document.createElement("div");
    avatar.className = "ai-avatar";
    avatar.style.width = "32px";
    avatar.style.height = "32px";
    avatar.style.fontSize = "16px";
    avatar.style.flexShrink = "0";
    avatar.textContent = "🤖";
    row.appendChild(avatar);
  }

  const bubble = document.createElement("div");
  bubble.className = "message-bubble";
  bubble.innerHTML = formatMarkdown(text);
  row.appendChild(bubble);

  container.appendChild(row);
  container.scrollTop = container.scrollHeight;
}

function showTypingIndicator() {
  const container = document.getElementById("chat-messages-container");
  if (!container) return null;

  const id = "typing-" + Date.now();
  const row = document.createElement("div");
  row.className = "message-row assistant";
  row.id = id;

  const avatar = document.createElement("div");
  avatar.className = "ai-avatar";
  avatar.style.width = "32px";
  avatar.style.height = "32px";
  avatar.style.fontSize = "16px";
  avatar.style.flexShrink = "0";
  avatar.textContent = "🤖";
  row.appendChild(avatar);

  const bubble = document.createElement("div");
  bubble.className = "message-bubble";
  bubble.innerHTML = "<em>Analyzing your profile & tailoring nutrition plan...</em>";
  row.appendChild(bubble);

  container.appendChild(row);
  container.scrollTop = container.scrollHeight;
  return id;
}

function removeTypingIndicator(id) {
  if (!id) return;
  const el = document.getElementById(id);
  if (el) el.remove();
}

function renderDietPlan(plan) {
  if (!plan) return;

  // Title & Metadata
  const titleEl = document.getElementById("plan-display-title");
  const condEl = document.getElementById("plan-display-condition");
  if (titleEl) titleEl.textContent = plan.title || "Custom Nutrition Protocol";
  if (condEl) condEl.textContent = plan.description || "Engineered for your unique metabolic profile & health targets";

  // Exact Targets
  const targets = plan.targets || {};
  const calEl = document.getElementById("target-calories");
  const protEl = document.getElementById("target-protein");
  const carbsEl = document.getElementById("target-carbs");
  const fatsEl = document.getElementById("target-fats");
  const waterEl = document.getElementById("target-water");

  if (calEl) calEl.textContent = (targets.daily_calories || 2000).toLocaleString();
  if (protEl) protEl.textContent = `${targets.protein_g || 130}g`;
  if (carbsEl) carbsEl.textContent = `${targets.carbs_g || 225}g`;
  if (fatsEl) fatsEl.textContent = `${targets.fats_g || 65}g`;
  if (waterEl) waterEl.textContent = `${targets.water_liters || 2.8}L (${targets.water_glasses || 11} gl)`;

  // Render Meal Timeline
  const timeline = document.getElementById("plan-timeline-container");
  if (timeline && plan.meals) {
    timeline.innerHTML = plan.meals.map(m => `
      <div class="timeline-meal-card">
        <div class="timeline-meal-header">
          <strong>${m.name}</strong>
          <span>${m.time || ''} • ${m.calories} kcal</span>
        </div>
        <h4>${m.dish || ''}</h4>
        <p>${m.description || ''}</p>
        <div class="ingredients-chips">
          ${(m.ingredients || []).map(ing => `<span class="ingredient-chip">${ing}</span>`).join("")}
        </div>
      </div>
    `).join("");
  }

  // Render Dietary Guidelines
  const guidelinesList = document.getElementById("plan-guidelines-list");
  if (guidelinesList) {
    const guidelines = plan.clinical_guidelines || {};
    const superfoods = (guidelines.superfoods || []).map(s => `<li><strong>Superfood to Prioritize:</strong> ${s}</li>`).join("");
    const avoid = (guidelines.foods_to_avoid || []).map(a => `<li><strong>Limit / Avoid:</strong> ${a}</li>`).join("");
    const timing = (guidelines.nutrient_timing || []).map(t => `<li><strong>Nutrient Timing:</strong> ${t}</li>`).join("");

    guidelinesList.innerHTML = superfoods + avoid + timing || "<li>Prioritize whole, minimally processed ingredients with adequate protein.</li>";
  }
}

function setupPlanSyncButtons() {
  const syncBtnTop = document.getElementById("btn-apply-plan-top");
  const syncBtnBottom = document.getElementById("btn-apply-plan-bottom");

  const handleSync = async () => {
    try {
      SmartHealth.notify("Syncing diet plan with meal planner & groceries...", "info");
      const result = await SmartHealth.request("/api/meals/apply-diet-plan", {
        method: "POST"
      });
      SmartHealth.notify("Diet plan applied to your Meal Planner & Grocery List!", "success");
    } catch (err) {
      SmartHealth.notify(err.message || "Failed to sync diet plan", "error");
    }
  };

  if (syncBtnTop) syncBtnTop.addEventListener("click", handleSync);
  if (syncBtnBottom) syncBtnBottom.addEventListener("click", handleSync);
}

async function loadInitialPlan() {
  try {
    const data = await SmartHealth.request("/api/ai/active-diet-plan");
    if (data && data.diet_plan) {
      currentDietPlan = data.diet_plan;
      renderDietPlan(data.diet_plan);
    }
  } catch (err) {}
}

function formatMarkdown(text) {
  if (!text) return "";
  
  let html = text;
  
  // Headers
  html = html.replace(/^### (.*$)/gim, '<h3 style="margin: 12px 0 6px 0; font-size: 1.15rem; font-weight: 800; color: var(--primary);">$1</h3>');
  html = html.replace(/^#### (.*$)/gim, '<h4 style="margin: 12px 0 4px 0; font-size: 1.02rem; font-weight: 700; color: var(--text-main);">$1</h4>');
  
  // Links [Title](URL)
  html = html.replace(/\[(.*?)\]\((https?:\/\/[^\s\)]+)\)/g, '<a href="$2" target="_blank" rel="noopener noreferrer" style="color: var(--primary); font-weight: 600; text-decoration: underline;">$1 ↗</a>');

  // Bold & Italic
  html = html.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>");
  html = html.replace(/\*(.*?)\*/g, "<em>$1</em>");
  
  // Bullet points • or - or *
  html = html.replace(/^[•\-\*] (.*$)/gim, '<li style="margin-left: 18px; list-style-type: disc; margin-bottom: 4px;">$1</li>');
  
  // Numbered list items 1. 2. 3.
  html = html.replace(/^(\d+)\.\s+(.*$)/gim, '<li style="margin-left: 18px; list-style-type: none; margin-bottom: 5px;"><strong style="color: var(--primary);">$1.</strong> $2</li>');
  
  // Paragraphs & Line Breaks
  html = html.replace(/\n\n/g, "<div style='height: 8px;'></div>");
  html = html.replace(/\n/g, "<br>");
  
  return html;
}
