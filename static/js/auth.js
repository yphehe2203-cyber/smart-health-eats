/**
 * Authentication Module: Login & Sign Up Controller
 */
document.addEventListener("DOMContentLoaded", () => {
  const authForm = document.getElementById("auth-form");
  const formTitle = document.getElementById("form-title");
  const formSubtitle = document.getElementById("form-subtitle");
  const submitBtn = document.getElementById("submit-btn");
  const toggleAuthLink = document.getElementById("toggle-auth-link");
  const nameGroup = document.getElementById("name-group");
  const genderGroup = document.getElementById("gender-group");

  let isSignUpMode = false;

  if (toggleAuthLink) {
    toggleAuthLink.addEventListener("click", (e) => {
      e.preventDefault();
      isSignUpMode = !isSignUpMode;
      updateFormState();
    });
  }

  function updateFormState() {
    if (isSignUpMode) {
      formTitle.textContent = "Create Your Account";
      formSubtitle.textContent = "Start your personalized nutrition and health journey";
      submitBtn.textContent = "Sign Up";
      nameGroup.style.display = "flex";
      genderGroup.style.display = "flex";
      toggleAuthLink.innerHTML = "Already have an account? <strong>Sign In</strong>";
    } else {
      formTitle.textContent = "Welcome Back";
      formSubtitle.textContent = "Log in to track your meals and health evolution";
      submitBtn.textContent = "Sign In";
      nameGroup.style.display = "none";
      genderGroup.style.display = "none";
      toggleAuthLink.innerHTML = "Don't have an account? <strong>Sign Up Free</strong>";
    }
  }

  if (authForm) {
    authForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      submitBtn.disabled = true;
      submitBtn.textContent = "Processing...";

      const email = document.getElementById("email").value.trim();
      const password = document.getElementById("password").value;

      try {
        if (isSignUpMode) {
          const name = document.getElementById("name").value.trim();
          const gender = document.getElementById("gender").value;

          const data = await SmartHealth.request("/api/auth/signup", {
            method: "POST",
            body: { name, email, password, gender }
          });

          SmartHealth.notify("Account created successfully! Let's set up your profile.", "success");
          setTimeout(() => {
            window.location.href = "/onboarding";
          }, 800);
        } else {
          const data = await SmartHealth.request("/api/auth/login", {
            method: "POST",
            body: { email, password }
          });

          SmartHealth.notify("Welcome back to SmartHealth Eats!", "success");
          setTimeout(() => {
            window.location.href = "/dashboard";
          }, 800);
        }
      } catch (err) {
        SmartHealth.notify(err.message, "error");
        submitBtn.disabled = false;
        submitBtn.textContent = isSignUpMode ? "Sign Up" : "Sign In";
      }
    });
  }
});
