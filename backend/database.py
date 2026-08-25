import sqlite3
import os
import json
from pathlib import Path

DEFAULT_DB_PATH = Path(__file__).resolve().parent / "smart_health_eats.db"

def get_db_connection(db_path=None):
    if db_path is None:
        db_path = os.environ.get("SMART_HEALTH_DB", str(DEFAULT_DB_PATH))
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db(db_path=None):
    conn = get_db_connection(db_path)
    cursor = conn.cursor()

    # Users Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE COLLATE NOCASE,
            password_hash TEXT NOT NULL,
            gender TEXT DEFAULT 'other',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Health & Check-in Records Table (Supports baseline assessment & weekly evolution tracking)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS health_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            checkin_type TEXT NOT NULL DEFAULT 'manual', -- 'baseline', 'weekly', 'manual'
            week_number INTEGER DEFAULT 1,
            age INTEGER NOT NULL,
            gender TEXT DEFAULT 'other',
            height_cm REAL NOT NULL,
            weight_kg REAL NOT NULL,
            activity_level TEXT NOT NULL,
            sleep_hours REAL NOT NULL,
            exercise_minutes INTEGER NOT NULL,
            exercise_hours REAL NOT NULL,
            disease_condition TEXT DEFAULT 'none',
            health_goals TEXT DEFAULT 'general-health',
            dietary_preferences TEXT DEFAULT '[]',
            bmi REAL NOT NULL,
            bmi_category TEXT NOT NULL,
            lifestyle_score INTEGER NOT NULL,
            lifestyle_category TEXT NOT NULL,
            energy_level INTEGER DEFAULT 7,
            notes TEXT DEFAULT '',
            symptoms TEXT DEFAULT '',
            delta_weight REAL DEFAULT 0.0,
            delta_bmi REAL DEFAULT 0.0,
            delta_lifestyle INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
        )
    """)

    # Generated Diet Plans Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS diet_plans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            health_condition TEXT NOT NULL,
            goal TEXT NOT NULL,
            dietary_preference TEXT DEFAULT 'balanced',
            daily_calories INTEGER NOT NULL,
            protein_g INTEGER NOT NULL,
            carbs_g INTEGER NOT NULL,
            fats_g INTEGER NOT NULL,
            water_liters REAL NOT NULL,
            water_glasses INTEGER NOT NULL,
            meal_schedule_json TEXT NOT NULL,
            clinical_guidelines_json TEXT NOT NULL,
            is_active INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
        )
    """)

    # Daily Meal Plans / Logs Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS meal_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            log_date TEXT NOT NULL, -- YYYY-MM-DD
            meal_type TEXT NOT NULL, -- 'breakfast', 'lunch', 'dinner', 'snack'
            recipe_name TEXT NOT NULL,
            calories INTEGER NOT NULL DEFAULT 0,
            protein_g REAL NOT NULL DEFAULT 0,
            carbs_g REAL NOT NULL DEFAULT 0,
            fats_g REAL NOT NULL DEFAULT 0,
            is_completed INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
        )
    """)

    # Grocery List Items
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS grocery_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            item_name TEXT NOT NULL,
            category TEXT DEFAULT 'produce',
            quantity TEXT DEFAULT '1',
            completed INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
        )
    """)

    # AI Chat Messages Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ai_chat_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            role TEXT NOT NULL, -- 'user', 'assistant', 'system'
            content TEXT NOT NULL,
            meta_json TEXT DEFAULT '{}',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
        )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully.")
