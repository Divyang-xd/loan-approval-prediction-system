from flask import Flask, request, jsonify
from flask_cors import CORS

from model import predict_loan, MODEL_ACCURACY

from database import (
    init_db,
    save_prediction,
    get_prediction_history,
    get_statistics,
    clear_prediction_history
)

import pandas as pd
from pathlib import Path


# ==========================================================
# FLASK APPLICATION
# ==========================================================

app = Flask(__name__)

CORS(app)


# ==========================================================
# PATH
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = (
    BASE_DIR.parent
    / "FRONTEND"
    / "data"
    / "loan_approval_dataset.csv"
)


# ==========================================================
# LOAD DATASET
# ==========================================================

try:

    df = pd.read_csv(DATA_PATH)

    df.columns = (
        df.columns
        .astype(str)
        .str.strip()
    )

    print()
    print("=" * 60)
    print("Dataset loaded successfully.")
    print("=" * 60)

    print("Dataset:", DATA_PATH)
    print("Rows:", len(df))
    print("Columns:", len(df.columns))

    print()

except Exception as e:

    print()
    print("Dataset loading error:", e)

    df = pd.DataFrame()


# ==========================================================
# INITIALIZE DATABASE
# ==========================================================

try:

    init_db()

except Exception as e:

    print(
        "Database initialization error:",
        e
    )


# ==========================================================
# HOME ROUTE
# ==========================================================

@app.route(
    "/",
    methods=["GET"]
)
def home():

    return jsonify({

        "success": True,

        "message":
            "Loan Approval Flask Backend is running.",

        "model_accuracy":
            MODEL_ACCURACY,

        "endpoints": [

            "/",

            "/health",

            "/statistics",

            "/predict",

            "/history",

            "/dataset"

        ]

    })


# ==========================================================
# HEALTH CHECK
# ==========================================================

@app.route(
    "/health",
    methods=["GET"]
)
def health():

    return jsonify({

        "success": True,

        "status":
            "healthy",

        "message":
            "Flask backend is running.",

        "model_accuracy":
            MODEL_ACCURACY

    })


# ==========================================================
# STATISTICS
# ==========================================================

@app.route(
    "/statistics",
    methods=["GET"]
)
def statistics():

    try:

        # Statistics from prediction database

        stats = get_statistics()

        return jsonify({

            "success": True,

            "total":
                stats["total_predictions"],

            "approved":
                stats["approved"],

            "rejected":
                stats["rejected"],

            "approval_rate":
                stats["approval_rate"],

            "rejection_rate":
                stats["rejection_rate"],

            "loan_type_counts":
                stats["loan_type_counts"],

            "model_accuracy":
                MODEL_ACCURACY

        })


    except Exception as e:

        print(
            "Statistics error:",
            e
        )

        return jsonify({

            "success": False,

            "error":
                str(e)

        }), 500


# ==========================================================
# LOAN PREDICTION
# ==========================================================

@app.route(
    "/predict",
    methods=["POST"]
)
def predict():

    try:

        # --------------------------------------------------
        # GET JSON DATA
        # --------------------------------------------------

        data = request.get_json(
            silent=True
        )


        if not data:

            return jsonify({

                "success": False,

                "error":
                    "No input data received."

            }), 400


        # --------------------------------------------------
        # REQUIRED FIELDS
        # --------------------------------------------------

        required_fields = [

            "applicant_name",

            "gender",

            "no_of_dependents",

            "education",

            "self_employed",

            "income_annum",

            "loan_amount",

            "loan_term",

            "cibil_score",

            "residential_assets_value",

            "commercial_assets_value",

            "luxury_assets_value",

            "bank_asset_value",

            "loan_type"

        ]


        missing_fields = [

            field

            for field in required_fields

            if field not in data
        ]


        if missing_fields:

            return jsonify({

                "success": False,

                "error":
                    "Missing required fields.",

                "missing_fields":
                    missing_fields

            }), 400


        # --------------------------------------------------
        # MODEL PREDICTION
        # --------------------------------------------------

        result = predict_loan(data)


        # --------------------------------------------------
        # GET RESULT
        # --------------------------------------------------

        prediction = str(

            result.get(
                "prediction",
                ""
            )

        ).strip()


        probability = result.get(
            "probability",
            None
        )


        reason = result.get(
            "reason",
            ""
        )


        # --------------------------------------------------
        # LOAN TYPE
        # --------------------------------------------------

        loan_type = str(

            data.get(
                "loan_type",
                ""
            )

        ).strip()


        # --------------------------------------------------
        # SAVE PREDICTION
        # --------------------------------------------------

        save_prediction(

            data=data,

            prediction=prediction,

            probability=probability,

            reason=reason

        )


        print()
        print("=" * 60)
        print("NEW LOAN PREDICTION")
        print("=" * 60)

        print(
            "Applicant:",
            data.get(
                "applicant_name",
                ""
            )
        )

        print(
            "Loan Type:",
            loan_type
        )

        print(
            "Prediction:",
            prediction
        )

        print(
            "Probability:",
            probability
        )

        print(
            "Reason:",
            reason
        )

        print("=" * 60)
        print()


        # --------------------------------------------------
        # RESPONSE
        # --------------------------------------------------

        return jsonify({

            "success": True,

            "prediction":
                prediction,

            "probability":
                probability,

            "reason":
                reason,

            "loan_type":
                loan_type,

            "model_accuracy":
                MODEL_ACCURACY,

            "saved":
                True

        })


    except Exception as e:

        print()
        print(
            "Prediction error:",
            e
        )


        return jsonify({

            "success": False,

            "error":
                str(e)

        }), 500


# ==========================================================
# GET PREDICTION HISTORY
# ==========================================================

@app.route(
    "/history",
    methods=["GET"]
)
def get_history():

    try:

        history = get_prediction_history(
            limit=100
        )


        return jsonify({

            "success": True,

            "history":
                history

        })


    except Exception as e:

        print(
            "History error:",
            e
        )


        return jsonify({

            "success": False,

            "error":
                str(e)

        }), 500


# ==========================================================
# CLEAR PREDICTION HISTORY
# ==========================================================

@app.route(
    "/history",
    methods=["DELETE"]
)
def clear_history():

    try:

        clear_prediction_history()


        return jsonify({

            "success": True,

            "message":
                "Prediction history cleared."

        })


    except Exception as e:

        print(
            "Clear history error:",
            e
        )


        return jsonify({

            "success": False,

            "error":
                str(e)

        }), 500


# ==========================================================
# DATASET
# ==========================================================

@app.route(
    "/dataset",
    methods=["GET"]
)
def dataset():

    try:

        if df.empty:

            return jsonify({

                "success": False,

                "error":
                    "Dataset not loaded."

            }), 500


        # --------------------------------------------------
        # FIRST 100 ROWS
        # --------------------------------------------------

        data = (

            df.head(100)

            .fillna("")

            .to_dict(
                orient="records"
            )

        )


        return jsonify({

            "success": True,

            "total_rows":
                len(df),

            "columns":
                list(df.columns),

            "data":
                data

        })


    except Exception as e:

        return jsonify({

            "success": False,

            "error":
                str(e)

        }), 500


# ==========================================================
# RUN FLASK
# ==========================================================

if __name__ == "__main__":

    print()

    print("=" * 60)

    print(
        "LOAN APPROVAL FLASK BACKEND"
    )

    print("=" * 60)

    print()

    print(
        "Dataset:",
        DATA_PATH
    )

    print()

    print(
        "Model Accuracy:",
        MODEL_ACCURACY
    )

    print()

    print(
        "Health:"
    )

    print(
        "http://127.0.0.1:5000/health"
    )

    print()

    print(
        "Prediction:"
    )

    print(
        "http://127.0.0.1:5000/predict"
    )

    print()

    print(
        "History:"
    )

    print(
        "http://127.0.0.1:5000/history"
    )

    print()

    print(
        "Statistics:"
    )

    print(
        "http://127.0.0.1:5000/statistics"
    )

    print()

    print(
        "Dataset:"
    )

    print(
        "http://127.0.0.1:5000/dataset"
    )

    print()

    print("=" * 60)

    print()


    app.run(

        host="127.0.0.1",

        port=5000,

        debug=False,

        use_reloader=False

    )