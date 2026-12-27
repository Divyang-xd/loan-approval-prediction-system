import sqlite3
from pathlib import Path
from datetime import datetime
import pandas as pd


DB_FILE = Path(__file__).parent / "loan_approval.db"


def get_connection():
    return sqlite3.connect(str(DB_FILE))


def create_database():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS prediction_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            applicant_name TEXT,
            gender TEXT,
            dependents INTEGER,
            education TEXT,
            self_employed TEXT,
            income REAL,
            loan_amount REAL,
            loan_term REAL,
            cibil_score REAL,
            residential_assets REAL,
            commercial_assets REAL,
            luxury_assets REAL,
            bank_assets REAL,
            prediction TEXT,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def get_statistics():

    create_database()

    conn = get_connection()

    total = conn.execute(
        "SELECT COUNT(*) FROM prediction_history"
    ).fetchone()[0]

    approved = conn.execute(
        """
        SELECT COUNT(*)
        FROM prediction_history
        WHERE LOWER(TRIM(prediction)) = 'approved'
        """
    ).fetchone()[0]

    rejected = conn.execute(
        """
        SELECT COUNT(*)
        FROM prediction_history
        WHERE LOWER(TRIM(prediction)) = 'rejected'
        """
    ).fetchone()[0]

    conn.close()

    rate = (approved / total * 100) if total else 0

    return total, approved, rejected, rate


def get_history():

    create_database()

    conn = get_connection()

    df = pd.read_sql_query(
        """
        SELECT *
        FROM prediction_history
        ORDER BY id DESC
        """,
        conn
    )

    conn.close()

    return df


def save_prediction(data, prediction):

    create_database()

    conn = get_connection()

    conn.execute(
        """
        INSERT INTO prediction_history (
            applicant_name,
            gender,
            dependents,
            education,
            self_employed,
            income,
            loan_amount,
            loan_term,
            cibil_score,
            residential_assets,
            commercial_assets,
            luxury_assets,
            bank_assets,
            prediction,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            data.get("applicant_name", ""),
            data.get("gender", ""),
            data.get("dependents", 0),
            data.get("education", ""),
            data.get("self_employed", ""),
            data.get("income", 0),
            data.get("loan_amount", 0),
            data.get("loan_term", 0),
            data.get("cibil_score", 0),
            data.get("residential_assets", 0),
            data.get("commercial_assets", 0),
            data.get("luxury_assets", 0),
            data.get("bank_assets", 0),
            prediction,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
    )

    conn.commit()
    conn.close()


# Create database automatically
create_database()