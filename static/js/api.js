/**
 * SmartHealth Eats: Core API & Storage Client
 */
const SmartHealth = {
  // Local storage wrapper
  Storage: {
    get(key, fallback = null) {
      try {
        const val = localStorage.getItem(key);
        return val ? JSON.parse(val) : fallback;
      } catch (e) {
        return fallback;
      }
    },
    set(key, val) {
      try {
        localStorage.setItem(key, JSON.stringify(val));
      } catch (e) {}
    },
    remove(key) {
      localStorage.removeItem(key);
    }
  },

  // Centralized API Request Helper
  async request(endpoint, options = {}) {
    const defaultHeaders = {
      "Content-Type": "application/json",
      "Accept": "application/json"
    };

    const config = {
      ...options,
      headers: {
        ...defaultHeaders,
        ...(options.headers || {})
      }
    };

    if (config.body && typeof config.body === "object") {
      config.body = JSON.stringify(config.body);
    }

    try {
      const response = await fetch(endpoint, config);
      const data = await response.json().catch(() => ({}));

      if (!response.ok) {
        throw new Error(data.error || `HTTP error ${response.status}`);
      }

      return data;
    } catch (err) {
      console.error(`API Error on ${endpoint}:`, err);
      throw err;
    }
  },

  // Toast Notifications
  notify(message, type = "success") {
    let container = document.getElementById("toast-container");
    if (!container) {
      container = document.createElement("div");
      container.id = "toast-container";
      document.body.appendChild(container);
    }

    const toast = document.createElement("div");
    toast.className = `notification notification-${type}`;
    
    let icon = "✓";
    if (type === "error") icon = "✕";
    if (type === "warning") icon = "⚠";
    if (type === "info") icon = "ℹ";

    toast.innerHTML = `<span>${icon}</span> <span>${message}</span>`;
    container.appendChild(toast);

    requestAnimationFrame(() => toast.classList.add("show"));

    setTimeout(() => {
      toast.classList.remove("show");
      setTimeout(() => toast.remove(), 300);
    }, 4000);
  },

  // Number Counter Animation
  animateValue(element, start, end, duration = 800) {
    if (!element) return;
    const startTime = performance.now();
    const isFloat = String(end).includes(".");

    function update(now) {
      const elapsed = now - startTime;
      const progress = Math.min(elapsed / duration, 1);
      const val = start + (end - start) * progress;

      element.textContent = isFloat ? val.toFixed(1) : Math.round(val).toLocaleString();

      if (progress < 1) {
        requestAnimationFrame(update);
      }
    }
    requestAnimationFrame(update);
  },

  // Format Dates
  formatDate(dateStr) {
    if (!dateStr) return "--";
    try {
      const date = new Date(dateStr.replace(" ", "T") + "Z");
      return new Intl.DateTimeFormat("en-US", {
        month: "short",
        day: "numeric",
        year: "numeric"
      }).format(date);
    } catch (e) {
      return dateStr;
    }
  },

  // Automatic Mobile Navigation & Off-Canvas Drawer Setup
  initMobileNav() {
    const appShell = document.querySelector(".app-shell");
    const sidebar = document.querySelector(".sidebar");
    if (!appShell || !sidebar) return;

    // 1. Create or ensure Close Button inside Sidebar
    if (!document.getElementById("sidebar-close-btn")) {
      const closeBtn = document.createElement("button");
      closeBtn.id = "sidebar-close-btn";
      closeBtn.className = "sidebar-close-btn";
      closeBtn.setAttribute("aria-label", "Close Navigation Menu");
      closeBtn.innerHTML = "✕";
      sidebar.appendChild(closeBtn);

      closeBtn.addEventListener("click", () => {
        SmartHealth.closeMobileSidebar();
      });
    }

    // 2. Create Backdrop Overlay
    let backdrop = document.getElementById("sidebar-backdrop");
    if (!backdrop) {
      backdrop = document.createElement("div");
      backdrop.id = "sidebar-backdrop";
      backdrop.className = "sidebar-backdrop";
      document.body.appendChild(backdrop);

      backdrop.addEventListener("click", () => {
        SmartHealth.closeMobileSidebar();
      });
    }

    // 3. Create Mobile Top Bar if not already in HTML
    if (!document.querySelector(".mobile-top-bar")) {
      const mobileTopBar = document.createElement("div");
      mobileTopBar.className = "mobile-top-bar";
      mobileTopBar.innerHTML = `
        <button class="mobile-menu-btn" id="mobile-menu-toggle-btn" aria-label="Open Navigation Menu">☰</button>
        <a href="/dashboard" class="mobile-brand-link">
          <img src="/static/images/logo.png" alt="WellPlate" class="mobile-brand-img">
          <span>WellPlate</span>
        </a>
        <div class="mobile-top-actions">
          <a href="/ai-nutritionist" class="mobile-ai-pill">🤖 AI Diet</a>
        </div>
      `;
      appShell.parentNode.insertBefore(mobileTopBar, appShell);

      const toggleBtn = document.getElementById("mobile-menu-toggle-btn");
      if (toggleBtn) {
        toggleBtn.addEventListener("click", () => {
          SmartHealth.toggleMobileSidebar();
        });
      }
    }

    // 4. Create Mobile Bottom Navigation Bar if not already in HTML
    if (!document.querySelector(".mobile-bottom-nav")) {
      const path = window.location.pathname;
      const bottomNav = document.createElement("nav");
      bottomNav.className = "mobile-bottom-nav";
      bottomNav.innerHTML = `
        <a href="/dashboard" class="mobile-tab-item ${path === '/dashboard' ? 'active' : ''}">
          <span class="tab-icon">⌂</span>
          <span>Today</span>
        </a>
        <a href="/ai-nutritionist" class="mobile-tab-item ${path === '/ai-nutritionist' ? 'active' : ''}">
          <span class="tab-icon">🤖</span>
          <span>AI Diet</span>
        </a>
        <a href="/meal-planner" class="mobile-tab-item ${path === '/meal-planner' ? 'active' : ''}">
          <span class="tab-icon">🍽️</span>
          <span>Meals</span>
        </a>
        <a href="/weekly-checkin" class="mobile-tab-item ${path === '/weekly-checkin' ? 'active' : ''}">
          <span class="tab-icon">📈</span>
          <span>Check-In</span>
        </a>
        <button class="mobile-tab-item" id="mobile-bottom-menu-btn">
          <span class="tab-icon">☰</span>
          <span>Menu</span>
        </button>
      `;
      document.body.appendChild(bottomNav);

      const bottomMenuBtn = document.getElementById("mobile-bottom-menu-btn");
      if (bottomMenuBtn) {
        bottomMenuBtn.addEventListener("click", () => {
          SmartHealth.toggleMobileSidebar();
        });
      }
    }

    // Auto-close sidebar when clicking any navigation link inside sidebar
    sidebar.querySelectorAll(".nav-item").forEach(item => {
      item.addEventListener("click", () => {
        SmartHealth.closeMobileSidebar();
      });
    });
  },

  toggleMobileSidebar() {
    const sidebar = document.querySelector(".sidebar");
    const backdrop = document.getElementById("sidebar-backdrop");
    if (!sidebar) return;

    const isOpen = sidebar.classList.toggle("mobile-open");
    if (backdrop) {
      backdrop.classList.toggle("active", isOpen);
    }
    if (isOpen) {
      document.body.style.overflow = "hidden";
    } else {
      document.body.style.overflow = "";
    }
  },

  closeMobileSidebar() {
    const sidebar = document.querySelector(".sidebar");
    const backdrop = document.getElementById("sidebar-backdrop");
    if (sidebar) sidebar.classList.remove("mobile-open");
    if (backdrop) backdrop.classList.remove("active");
    document.body.style.overflow = "";
  }
};

window.SmartHealth = SmartHealth;
window.WellPlate = SmartHealth;

// Automatically initialize mobile navigation when DOM is ready
document.addEventListener("DOMContentLoaded", () => {
  SmartHealth.initMobileNav();
});
