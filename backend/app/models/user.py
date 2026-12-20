from app.config.sqliteConfig import get_db


def create_user(google_id, name, email, picture):
    conn = get_db()
    try:
        with conn:
            conn.execute("INSERT OR IGNORE INTO users (uid, name, email, profile_pic) VALUES (?, ?, ?, ?)", (google_id, name, email, picture))
    finally:
        conn.close()


def get_user_by_google_id(google_id):
    conn = get_db()
    try:
        return conn.execute("SELECT * FROM users WHERE uid = ?", (google_id,)).fetchone()
    finally:
        conn.close()
