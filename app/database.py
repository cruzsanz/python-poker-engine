import duckdb
import os

DB_PATH = "data/poker.db"


def get_conn():
    os.makedirs("data", exist_ok=True)
    return duckdb.connect(DB_PATH)


def init_db():
    conn = get_conn()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS decisions (
        position VARCHAR,
        hand VARCHAR,
        action VARCHAR,
        expected_action VARCHAR,
        correct BOOLEAN
    )
    """)
    conn.execute("""
    CREATE TABLE IF NOT EXISTS trainer_stats (
        stat_name VARCHAR PRIMARY KEY,
        stat_value INTEGER
    )
    """)
    conn.close()


def log_decision(position, hand, action, expected_action, correct):
    conn = get_conn()

    conn.execute("""
        INSERT INTO decisions (position, hand, action, expected_action, correct)
        VALUES (?, ?, ?, ?, ?)
    """, (position, hand, action, expected_action, correct))

    conn.close()

def get_high_score():
    conn = get_conn()

    result = conn.execute("""
        SELECT stat_value
        FROM trainer_stats
        WHERE stat_name = 'high_score'
    """).fetchone()
    conn.close()

    return result[0] if result else 0

def save_high_score(score):
    conn = get_conn()

    conn.execute("""
        DELETE FROM trainer_stats
        WHERE stat_name = 'high_score'
    """)

    conn.execute("""
        INSERT INTO trainer_stats
        VALUES ('high_score', ?)
    """, (score,))

    conn.close()
