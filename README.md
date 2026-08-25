# SmartHealth Eats — Unified Clinical Health & Nutrition OS 🥗

> **A modern, full-stack personal nutrition and clinical preventive health operating system.**  
> Combining diagnostic health assessments, BMI calculation, and clinical recommendations with personalized meal planning, macro tracking, recipe generation, an **AI Nutritionist Chatbox**, and a **Weekly Body Evolution & History Engine**.

---

## 🌟 Key Capabilities

1. **4-Phase Onboarding & Diagnostic Baseline**:
   - **Phase 1 (Basic Stats)**: Age, gender, height (cm), current weight (kg), activity level, sleep hours, exercise minutes/day.
   - **Phase 2 (Health Goals)**: Weight Loss, Muscle Gain, Maintenance, Manage Condition.
   - **Phase 3 (Conditions & Preferences)**: Dietary filters (Vegetarian, Vegan, Gluten-Free, Dairy-Free, Keto, Low-Sodium) + Specific Health Conditions (Diabetes, Hypertension, Thyroid, PCOS, Fatty Liver, TB, or custom natural language input).
   - **Phase 4 (Baseline Review)**: Real-time BMI calculation, WHO category classification, lifestyle vitality scoring (0–100), and **automatic baseline storage in your private database history**.

2. **AI Clinical Nutritionist Chatbox & Tailored Diet Plan Generator**:
   - Interactive chatbox where users can describe any symptom, preference, or condition in their own words.
   - Generates a **Complete Tailored Diet Plan** with exact daily targets:
     - **Daily Calories** (kcal/day)
     - **Protein** (g/day)
     - **Carbohydrates** (g/day)
     - **Healthy Fats** (g/day)
     - **Water Intake** (Liters & glasses/day)
     - **Structured Meal Schedule**: Breakfast, Mid-Morning Snack, Lunch, Evening Snack, Dinner, and Bedtime Calming Infusion.
     - **Clinical Guidelines**: Specific superfoods to prioritize, harmful foods to avoid, and nutrient timing rules.
     - **One-Click Action**: *"Apply to My Meal Plan"* button automatically adds meals to the Meal Planner and populates your Grocery List!
   - Dual Engine: Works out-of-the-box with built-in clinical dietitian rules, and optionally connects to Google Gemini API when `GEMINI_API_KEY` is provided.

3. **Weekly Check-In & Body Evolution History Engine**:
   - Check in every week with updated weight, sleep, activity, energy level (1–10), and symptoms.
   - **Body Transformation Readout**: Automatically calculates $\Delta$ Weight (kg), $\Delta$ BMI, and $\Delta$ Lifestyle Score against both Day 1 Baseline and last week's check-in.
   - Generates a natural language **Physiological Evolution Narrative** (e.g. *"You have lost 1.6 kg since starting your diet plan! Your metabolic consistency is showing clear physical results"*).
   - Provides **AI Diet Calibration Advice** for upcoming weeks.
   - Chronological table and lifestyle momentum trend bars.

4. **SmartEats Nutrition OS**:
   - **Dashboard** (`/dashboard`): Live SVG calorie ring, protein/carbs/fats progress bars, interactive water glass logger (+1 glass incrementer), BMI gauge meter, and today's meal schedule.
   - **Meal Planner** (`/meal-planner`): Daily and multi-day meal scheduler with recipe details.
   - **Recipe Studio** (`/recipe-studio`): Search and filter recipes by dietary style and medical conditions.
   - **Smart Grocery List** (`/grocery-list`): Dynamic checklist synced with diet plan ingredients.
   - **Weekly Insights** (`/weekly-summary`): Compliance analytics, hydration averages, and macro balance charts.

---

## 📁 Portable Project Structure

```
SmartHealthEats/
├── backend/
│   ├── __init__.py
│   ├── app.py                   # Main Flask application & API gateway
│   ├── database.py              # SQLite database schema & connection management
│   ├── auth_service.py          # Secure user registration, PBKDF2 hashing, sessions
│   ├── health_engine.py         # BMI calculation, lifestyle scoring, clinical rules
│   ├── ai_diet_engine.py        # AI Chatbox, macro calculations, diet plan generator
│   ├── evolution_engine.py      # Weekly check-in comparison & body transformation analysis
│   └── smart_health_eats.db     # SQLite database (auto-generated)
├── static/
│   ├── css/
│   │   ├── main.css             # Universal design system & CSS variables
│   │   ├── auth.css             # Sign In / Sign Up styling
│   │   ├── onboarding.css       # 4-Phase onboarding stepper & baseline preview
│   │   ├── dashboard.css        # Dashboard layout, SVG calorie ring, macro bars
│   │   ├── ai_chat.css          # AI Chatbox & diet plan presentation card
│   │   └── evolution.css        # Weekly check-in form & transformation readout
│   └── js/
│       ├── api.js               # Centralized fetch client, storage, and notifications
│       ├── auth.js              # Authentication controller
│       ├── onboarding.js        # 4-Phase stepper controller & live baseline calculation
│       ├── dashboard.js         # Dashboard rendering, macro rings, water logger
│       ├── ai_chat.js           # AI chatbox, quick prompts, plan synchronization
│       ├── weekly_checkin.js    # Weekly check-in submission & body comparison modal
│       └── health_history.js    # Check-in history table & trendline charts
├── templates/
│   ├── index.html               # Landing page & feature overview
│   ├── login.html               # Sign In / Sign Up page
│   ├── onboarding.html          # 4-Phase Setup & Health Baseline
│   ├── dashboard.html           # Main Health & Nutrition Dashboard
│   ├── ai_nutritionist.html     # Dedicated AI Diet Studio & Chat
│   ├── weekly_checkin.html      # Weekly Body Check-In & Transformation Tracker
│   ├── health_history.html      # History logs & evolution timeline
│   ├── meal_planner.html        # Meal planner
│   ├── recipe_studio.html       # Recipe studio
│   ├── grocery_list.html        # Dynamic grocery list
│   ├── weekly_summary.html      # Weekly nutrition insights
│   └── profile.html             # User profile settings
├── tests/
│   ├── test_health_engine.py    # Unit tests for BMI & lifestyle algorithms
│   ├── test_ai_diet.py          # Unit tests for macro targets & AI diet plans
│   ├── test_evolution.py        # Unit tests for weekly deltas & transformation reports
│   └── test_api_auth.py         # Integration tests for auth & REST APIs
├── .vscode/
│   ├── settings.json            # VS Code Python & Pytest configuration
│   ├── launch.json              # F5 debug configurations for Flask and Pytest
│   └── tasks.json               # VS Code build and test tasks
├── .env.example                 # Environment configuration template
├── .gitignore                   # Standard Python gitignore
├── requirements.txt             # Python dependencies
├── run.py                       # Startup script with auto-port selector
└── start.bat                    # One-click Windows launch script
```

---

## 💻 Opening & Developing in VS Code

### 1. Open the Project in VS Code
Open VS Code, press `Ctrl+K, Ctrl+O` (or click **File > Open Folder**), and select:
```
C:\Users\ypate\OneDrive\Desktop\SmartHealthEats
```
*(or run `code C:\Users\ypate\OneDrive\Desktop\SmartHealthEats` in PowerShell)*

### 2. Run the Application
You can run the application in three easy ways:
- **Option A (One-Click Batch)**: Double click `start.bat`.
- **Option B (VS Code Debugger)**: Press **F5** in VS Code to launch with debugger attached.
- **Option C (Terminal)**:
  ```powershell
  python run.py
  ```
The server will start on: **`http://127.0.0.1:5050`** (or `http://127.0.0.1:5000`).

### 3. Run Automated Tests
In VS Code, open the terminal and run:
```powershell
python -m pytest tests -v
```
All 12 automated unit and integration test suites will execute.

---

## 📡 REST API Reference

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/api/auth/signup` | Register a new user |
| `POST` | `/api/auth/login` | Sign in to an existing account |
| `POST` | `/api/auth/logout` | Sign out current user session |
| `GET` | `/api/auth/me` | Fetch current authenticated user |
| `POST` | `/api/health/assessment` | Submit 4-phase assessment & record baseline |
| `GET` | `/api/health/latest` | Retrieve latest health assessment |
| `GET` | `/api/health/history` | Retrieve full history of check-ins |
| `POST` | `/api/ai/chat` | Send prompt to AI Nutritionist |
| `POST` | `/api/ai/generate-diet-plan` | Generate full diet plan with exact macros |
| `GET` | `/api/ai/active-diet-plan` | Get currently active diet protocol |
| `POST` | `/api/evolution/checkin` | Submit weekly body check-in & compute deltas |
| `GET` | `/api/evolution/transformation` | Get body transformation readout |
| `POST` | `/api/meals/apply-diet-plan` | Sync diet plan to Meal Planner & Groceries |
| `GET` | `/api/grocery/list` | Fetch grocery items |
| `POST` | `/api/grocery/add` | Add an ingredient to grocery list |
| `POST` | `/api/grocery/toggle` | Toggle completion status of grocery item |
| `GET` | `/api/stats/dashboard-summary` | Aggregated dashboard metrics |

---

## 🌿 License & Privacy
All medical inputs and dietary history are stored locally in your private SQLite database (`backend/smart_health_eats.db`).
