import sqlite3
from pathlib import Path

DB_PATH = "data/leads_results.db"

def init_db():
    Path("data").mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT, email TEXT, company TEXT,
            job_title TEXT, message TEXT, phone TEXT,
            lead_score INTEGER, industry TEXT,
            business_need TEXT, recommended_action TEXT,
            reasoning TEXT,
            processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def save_lead(lead: dict, analysis: dict):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        INSERT INTO leads (name, email, company, job_title, message,
            lead_score, industry, business_need, recommended_action, reasoning)
        VALUES (?,?,?,?,?,?,?,?,?,?)
    """, (
        lead["name"], lead["email"], lead["company"],
        lead["job_title"], lead["message"],
        analysis["lead_score"], analysis["industry"],
        analysis["business_need"], analysis["recommended_action"],
        analysis["reasoning"]
    ))
    conn.commit()
    conn.close()

def fetch_all() -> list[dict]:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    rows = conn.execute("SELECT * FROM leads ORDER BY lead_score DESC").fetchall()
    conn.close()
    return [dict(r) for r in rows]