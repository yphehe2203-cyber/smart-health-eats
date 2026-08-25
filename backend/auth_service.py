"""
Authentication Service: Secure Registration, Login, and User Validation
"""
import re
from werkzeug.security import generate_password_hash, check_password_hash
from backend.database import get_db_connection

def validate_credentials(email, password, name=None):
    if name is not None:
        name = str(name).strip()
        if len(name) < 2:
            return False, "Name must be at least 2 characters long."

    email = str(email).strip().lower()
    email_regex = r"^[^\s@]+@[^\s@]+\.[^\s@]+$"
    if not email or not re.match(email_regex, email) or len(email) > 255:
        return False, "Please enter a valid email address."

    if not isinstance(password, str) or len(password) < 6:
        return False, "Password must be at least 6 characters long."

    return True, None

def register_user(name, email, password, gender="other", db_path=None):
    valid, err = validate_credentials(email, password, name)
    if not valid:
        return None, err

    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    pwd_hash = generate_password_hash(password)

    try:
        cursor.execute(
            "INSERT INTO users (name, email, password_hash, gender) VALUES (?, ?, ?, ?)",
            (name.strip(), email.strip().lower(), pwd_hash, gender)
        )
        conn.commit()
        user_id = cursor.lastrowid
        cursor.execute("SELECT id, name, email, gender, created_at FROM users WHERE id = ?", (user_id,))
        user = dict(cursor.fetchone())
        conn.close()
        return user, None
    except Exception as e:
        conn.close()
        if "UNIQUE" in str(e) or "unique" in str(e).lower():
            return None, "An account with this email already exists."
        return None, f"Registration failed: {str(e)}"

def authenticate_user(email, password, db_path=None):
    valid, err = validate_credentials(email, password)
    if not valid:
        return None, err

    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email = ? COLLATE NOCASE", (email.strip().lower(),))
    row = cursor.fetchone()
    conn.close()

    if row is None or not check_password_hash(row["password_hash"], password):
        return None, "Invalid email or password."

    return {
        "id": row["id"],
        "name": row["name"],
        "email": row["email"],
        "gender": row["gender"],
        "created_at": row["created_at"]
    }, None

def get_user_by_id(user_id, db_path=None):
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email, gender, created_at FROM users WHERE id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None
