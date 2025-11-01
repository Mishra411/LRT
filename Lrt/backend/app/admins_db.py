import sqlite3
import hashlib
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "admins.db")

def get_conn():
    return sqlite3.connect(DB_PATH)

def hash_password(password):
    """Return SHA-256 hash of the password."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def init_db():
    """Create admin table with 4 initial admins if it doesn't exist."""
    conn = get_conn()
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS admins (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)
    # Insert 4 admins (replace passwords here)
    admins = [
        ("admin1", hash_password("pass1")),
        ("admin2", hash_password("pass2")),
        ("admin3", hash_password("pass3")),
        ("admin4", hash_password("pass4")),
    ]
    for u, p in admins:
        try:
            c.execute("INSERT INTO admins (username, password) VALUES (?, ?)", (u, p))
        except sqlite3.IntegrityError:
            pass  # Already exists
    conn.commit()
    conn.close()

def login():
    """Login an admin by verifying username and password."""
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()
    hashed = hash_password(password)

    conn = get_conn()
    c = conn.cursor()
    c.execute("SELECT * FROM admins WHERE username = ? AND password = ?", (username, hashed))
    res = c.fetchone()
    conn.close()

    if not res:
        print("Invalid username or password.")
        return None
    print(f"Welcome, {username}!")
    return {"id": res[0], "username": res[1]}

# 3️⃣ Usage
if __name__ == "__main__":
    init_db()  # Make sure database and 4 admins exist
    admin = login()
    if admin:
        print("You can now access admin features.")
