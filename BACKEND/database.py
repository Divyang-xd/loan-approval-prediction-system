import sqlite3
from pathlib import Path


# ==========================================================
# DATABASE PATH
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = BASE_DIR / "loan_approval.db"


# ==========================================================
# DATABASE CONNECTION
# ==========================================================

def get_connection():

    conn = sqlite3.connect(
        str(DB_PATH)
    )

    conn.row_factory = sqlite3.Row

    return conn


# ==========================================================
# INITIALIZE DATABASE
# ==========================================================

def init_db():

    conn = get_connection()

    cursor = conn.cursor()

    # ------------------------------------------------------
    # CREATE PREDICTION HISTORY TABLE
    # ------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS prediction_history (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            applicant_name TEXT,

            gender TEXT,

            no_of_dependents INTEGER,

            education TEXT,

            self_employed TEXT,

            income_annum REAL,

            loan_amount REAL,

            loan_term INTEGER,

            cibil_score INTEGER,

            residential_assets_value REAL,

            commercial_assets_value REAL,

            luxury_assets_value REAL,

            bank_asset_value REAL,

            loan_type TEXT,

            prediction TEXT,

            probability REAL,

            reason TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    conn.commit()

    conn.close()

    print(
        "Database initialized successfully."
    )

    print(
        "Database:",
        DB_PATH
    )


# ==========================================================
# SAVE PREDICTION
# ==========================================================

def save_prediction(
    data,
    prediction,
    probability,
    reason
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO prediction_history (

            applicant_name,

            gender,

            no_of_dependents,

            education,

            self_employed,

            income_annum,

            loan_amount,

            loan_term,

            cibil_score,

            residential_assets_value,

            commercial_assets_value,

            luxury_assets_value,

            bank_asset_value,

            loan_type,

            prediction,

            probability,

            reason

        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

    """, (

        data.get(
            "applicant_name",
            ""
        ),

        data.get(
            "gender",
            ""
        ),

        data.get(
            "no_of_dependents",
            0
        ),

        data.get(
            "education",
            ""
        ),

        data.get(
            "self_employed",
            ""
        ),

        data.get(
            "income_annum",
            0
        ),

        data.get(
            "loan_amount",
            0
        ),

        data.get(
            "loan_term",
            0
        ),

        data.get(
            "cibil_score",
            0
        ),

        data.get(
            "residential_assets_value",
            0
        ),

        data.get(
            "commercial_assets_value",
            0
        ),

        data.get(
            "luxury_assets_value",
            0
        ),

        data.get(
            "bank_asset_value",
            0
        ),

        data.get(
            "loan_type",
            ""
        ),

        prediction,

        probability,

        reason

    ))

    conn.commit()

    conn.close()


# ==========================================================
# GET PREDICTION HISTORY
# ==========================================================

def get_prediction_history(
    limit=100
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *

        FROM prediction_history

        ORDER BY id DESC

        LIMIT ?
    """, (
        limit,
    ))

    rows = cursor.fetchall()

    conn.close()

    return [
        dict(row)
        for row in rows
    ]


# ==========================================================
# GET STATISTICS
# ==========================================================

def get_statistics():

    conn = get_connection()

    cursor = conn.cursor()

    # ------------------------------------------------------
    # TOTAL
    # ------------------------------------------------------

    cursor.execute("""
        SELECT COUNT(*)
        FROM prediction_history
    """)

    total = cursor.fetchone()[0]


    # ------------------------------------------------------
    # APPROVED
    # ------------------------------------------------------

    cursor.execute("""
        SELECT COUNT(*)

        FROM prediction_history

        WHERE LOWER(prediction) = 'approved'
    """)

    approved = cursor.fetchone()[0]


    # ------------------------------------------------------
    # REJECTED
    # ------------------------------------------------------

    cursor.execute("""
        SELECT COUNT(*)

        FROM prediction_history

        WHERE LOWER(prediction) = 'rejected'
    """)

    rejected = cursor.fetchone()[0]


    # ------------------------------------------------------
    # APPROVAL RATE
    # ------------------------------------------------------

    if total > 0:

        approval_rate = round(
            (approved / total) * 100,
            2
        )

    else:

        approval_rate = 0.0


    # ------------------------------------------------------
    # REJECTION RATE
    # ------------------------------------------------------

    if total > 0:

        rejection_rate = round(
            (rejected / total) * 100,
            2
        )

    else:

        rejection_rate = 0.0


    # ------------------------------------------------------
    # LOAN TYPE STATISTICS
    # ------------------------------------------------------

    cursor.execute("""
        SELECT

            loan_type,

            COUNT(*) AS count

        FROM prediction_history

        GROUP BY loan_type

        ORDER BY count DESC
    """)

    loan_type_rows = cursor.fetchall()


    loan_type_counts = {

        row["loan_type"]:
            row["count"]

        for row in loan_type_rows

        if row["loan_type"]
    }


    conn.close()


    return {

        "total_predictions":
            total,

        "approved":
            approved,

        "rejected":
            rejected,

        "approval_rate":
            approval_rate,

        "rejection_rate":
            rejection_rate,

        "loan_type_counts":
            loan_type_counts
    }


# ==========================================================
# CLEAR HISTORY
# ==========================================================

def clear_prediction_history():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM prediction_history
    """)

    conn.commit()

    conn.close()