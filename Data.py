import sqlite3

class Database:
    def __init__(self, path="mood.db"):
        self.conn = sqlite3.connect(path)
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            energy INTEGER,
            stress INTEGER,
            sleep INTEGER,
            anxiety INTEGER,
            positive INTEGER,
            mood TEXT,
            created_at TEXT
        )
        """)
        self.conn.commit()

    def add_entry(self, data):
        self.cursor.execute("""
        INSERT INTO entries (energy, stress, sleep, anxiety, positive, mood, created_at)
        VALUES (?, ?, ?, ?, ?, ?, datetime('now'))
        """, data)
        self.conn.commit()

    def add_entry_full(self, row):
        self.cursor.execute("""
        INSERT INTO entries (energy, stress, sleep, anxiety, positive, mood, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, row)
        self.conn.commit()

    def get_all(self):
        self.cursor.execute("SELECT * FROM entries ORDER BY id DESC")
        return self.cursor.fetchall()

    def delete(self, entry_id):
        self.cursor.execute("DELETE FROM entries WHERE id=?", (entry_id,))
        self.conn.commit()
