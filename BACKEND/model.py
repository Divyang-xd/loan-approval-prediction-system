# ============================================================
# Loan Approval Prediction Model
# ============================================================

import os
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


# ============================================================
# DATASET PATH
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_PATH = os.path.join(
    BASE_DIR,
    "..",
    "FRONTEND",
    "data",
    "loan_approval_dataset.csv"
)


# ============================================================
# LOAN TYPE RULES
# ============================================================
# These are project/demo rules.
# They are NOT official bank eligibility rules.

LOAN_TYPE_RULES = {

    "Home Loan": {
        "min_cibil": 650,
        "max_income_ratio": 8
    },

    "Car Loan": {
        "min_cibil": 600,
        "max_income_ratio": 6
    },

    "Education Loan": {
        "min_cibil": 550,
        "max_income_ratio": 10
    },

    "Business Loan": {
        "min_cibil": 650,
        "max_income_ratio": 5
    },

    "Personal Loan": {
        "min_cibil": 700,
        "max_income_ratio": 4
    },

    "Agriculture Loan": {
        "min_cibil": 550,
        "max_income_ratio": 8
    },

    "Medical Loan": {
        "min_cibil": 550,
        "max_income_ratio": 6
    },

    "Marriage Loan": {
        "min_cibil": 600,
        "max_income_ratio": 4
    }
}


# ============================================================
# LOAD DATASET
# ============================================================

if not os.path.exists(DATASET_PATH):

    raise FileNotFoundError(
        f"Dataset not found:\n{DATASET_PATH}"
    )


df = pd.read_csv(DATASET_PATH)


# ============================================================
# CLEAN COLUMN NAMES
# ============================================================

df.columns = df.columns.str.strip()


# ============================================================
# CHECK TARGET
# ============================================================

TARGET = "loan_status"

if TARGET not in df.columns:

    raise ValueError(
        f"Target column '{TARGET}' not found in dataset.\n"
        f"Available columns: {list(df.columns)}"
    )


# ============================================================
# CLEAN TARGET VALUES
# ============================================================

df[TARGET] = (
    df[TARGET]
    .astype(str)
    .str.strip()
    .str.title()
)


# ============================================================
# REMOVE UNNECESSARY COLUMNS
# ============================================================

DROP_COLUMNS = [
    "loan_id",
    "Indian_Name",
    "id"
]

existing_drop_columns = [
    col for col in DROP_COLUMNS
    if col in df.columns
]


X = df.drop(
    columns=[TARGET] + existing_drop_columns
)

y = df[TARGET]


# ============================================================
# IDENTIFY NUMERIC / CATEGORICAL COLUMNS
# ============================================================

numeric_features = X.select_dtypes(
    include=["int64", "float64"]
).columns.tolist()


categorical_features = X.select_dtypes(
    include=["object"]
).columns.tolist()


# ============================================================
# NUMERIC PIPELINE
# ============================================================

numeric_pipeline = Pipeline(
    steps=[
        (
            "imputer",
            SimpleImputer(strategy="median")
        )
    ]
)


# ============================================================
# CATEGORICAL PIPELINE
# ============================================================

categorical_pipeline = Pipeline(
    steps=[
        (
            "imputer",
            SimpleImputer(strategy="most_frequent")
        ),

        (
            "onehot",
            OneHotEncoder(
                handle_unknown="ignore"
            )
        )
    ]
)


# ============================================================
# PREPROCESSOR
# ============================================================

preprocessor = ColumnTransformer(
    transformers=[
        (
            "numeric",
            numeric_pipeline,
            numeric_features
        ),

        (
            "categorical",
            categorical_pipeline,
            categorical_features
        )
    ]
)


# ============================================================
# RANDOM FOREST MODEL
# ============================================================

random_forest = RandomForestClassifier(
    n_estimators=300,
    random_state=42,
    class_weight="balanced"
)


# ============================================================
# COMPLETE ML PIPELINE
# ============================================================

model = Pipeline(
    steps=[
        (
            "preprocessor",
            preprocessor
        ),

        (
            "classifier",
            random_forest
        )
    ]
)


# ============================================================
# TRAIN / TEST SPLIT
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ============================================================
# TRAIN MODEL
# ============================================================

model.fit(
    X_train,
    y_train
)


# ============================================================
# MODEL ACCURACY
# ============================================================

y_pred = model.predict(X_test)

MODEL_ACCURACY = accuracy_score(
    y_test,
    y_pred
)


print("=" * 60)
print("LOAN APPROVAL MODEL")
print("=" * 60)

print(
    f"Dataset rows      : {len(df)}"
)

print(
    f"Training rows     : {len(X_train)}"
)

print(
    f"Testing rows      : {len(X_test)}"
)

print(
    f"Features          : {len(X.columns)}"
)

print(
    f"Model Accuracy    : {MODEL_ACCURACY * 100:.2f}%"
)

print("=" * 60)


# ============================================================
# PREDICTION FUNCTION
# ============================================================

def predict_loan(data):
    """
    Predict loan approval.

    Loan type is handled using project-specific rules,
    while the Random Forest model predicts using the
    original dataset features.
    """

    # --------------------------------------------------------
    # GET LOAN TYPE
    # --------------------------------------------------------

    loan_type = data.get(
        "loan_type",
        "Home Loan"
    )


    # --------------------------------------------------------
    # VALIDATE LOAN TYPE
    # --------------------------------------------------------

    if loan_type not in LOAN_TYPE_RULES:

        return {
            "prediction": "Rejected",
            "probability": 1.0,
            "reason": "Invalid loan type selected."
        }


    rules = LOAN_TYPE_RULES[loan_type]


    # --------------------------------------------------------
    # GET IMPORTANT VALUES
    # --------------------------------------------------------

    try:

        cibil_score = float(
            data.get("cibil_score", 0)
        )

        income_annum = float(
            data.get("income_annum", 0)
        )

        loan_amount = float(
            data.get("loan_amount", 0)
        )

    except (ValueError, TypeError):

        return {
            "prediction": "Rejected",
            "probability": 1.0,
            "reason": "Invalid numeric information provided."
        }


    # --------------------------------------------------------
    # BASIC VALIDATION
    # --------------------------------------------------------

    if income_annum <= 0:

        return {
            "prediction": "Rejected",
            "probability": 1.0,
            "reason": "Annual income must be greater than zero."
        }


    if loan_amount <= 0:

        return {
            "prediction": "Rejected",
            "probability": 1.0,
            "reason": "Loan amount must be greater than zero."
        }


    # ========================================================
    # LOAN TYPE RULE 1 - CIBIL
    # ========================================================

    if cibil_score < rules["min_cibil"]:

        return {
            "prediction": "Rejected",
            "probability": 1.0,
            "reason": (
                f"{loan_type} requires a minimum project "
                f"CIBIL score of {rules['min_cibil']}. "
                f"Applicant CIBIL score is {int(cibil_score)}."
            )
        }


    # ========================================================
    # LOAN TYPE RULE 2 - LOAN / INCOME RATIO
    # ========================================================

    income_ratio = loan_amount / income_annum


    if income_ratio > rules["max_income_ratio"]:

        return {
            "prediction": "Rejected",
            "probability": 1.0,
            "reason": (
                f"The requested loan amount is too high for "
                f"the applicant's annual income for {loan_type}. "
                f"Maximum project ratio is "
                f"{rules['max_income_ratio']}×."
            )
        }


    # ========================================================
    # PREPARE DATA FOR ML MODEL
    # ========================================================
    #
    # loan_type is NOT in the original dataset.
    # Therefore it is used by the rule layer above and
    # removed before sending data to Random Forest.

    prediction_data = data.copy()


    # Remove fields that are not ML features

    for column in [
        "loan_type",
        "Indian_Name",
        "loan_id",
        "id"
    ]:

        prediction_data.pop(
            column,
            None
        )


    # --------------------------------------------------------
    # CREATE DATAFRAME
    # --------------------------------------------------------

    input_df = pd.DataFrame(
        [prediction_data]
    )


    # --------------------------------------------------------
    # MAKE SURE SAME FEATURES AS TRAINING
    # --------------------------------------------------------

    input_df = input_df.reindex(
        columns=X.columns
    )


    # ========================================================
    # RANDOM FOREST PREDICTION
    # ========================================================

    ml_prediction = model.predict(
        input_df
    )[0]


    # ========================================================
    # PREDICTION PROBABILITY
    # ========================================================

    probabilities = model.predict_proba(
        input_df
    )[0]


    classes = model.classes_


    # Probability of predicted class

    predicted_index = list(classes).index(
        ml_prediction
    )

    ml_probability = float(
        probabilities[predicted_index]
    )


    # ========================================================
    # FINAL RESULT
    # ========================================================

    if str(ml_prediction).lower() == "approved":

        final_prediction = "Approved"

        reason = (
            f"The applicant meets the project eligibility "
            f"rules for {loan_type}. "
            f"CIBIL score is {int(cibil_score)}, "
            f"which is above the required minimum of "
            f"{rules['min_cibil']}. "
            f"The loan-to-income ratio is "
            f"{income_ratio:.2f}×, within the allowed "
            f"limit of {rules['max_income_ratio']}×. "
            f"The Random Forest model predicts approval."
        )

    else:

        final_prediction = "Rejected"

        reason = (
            f"The applicant meets the basic project rules "
            f"for {loan_type}, but the Random Forest model "
            f"predicts that the loan should be rejected "
            f"based on the applicant's overall profile."
        )


    # ========================================================
    # RETURN RESULT
    # ========================================================

    return {
        "prediction": final_prediction,

        "probability": ml_probability,

        "reason": reason
    }