import streamlit as st
import pandas as pd
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# =====================================================
# PAGE TITLE
# =====================================================

st.title("🤖 Model Evaluation")

st.write(
    "Evaluate the Machine Learning model using the "
    "loan approval dataset."
)

st.divider()


# =====================================================
# DATASET PATH
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    BASE_DIR
    / "data"
    / "loan_approval_dataset.csv"
)


# =====================================================
# CHECK DATASET
# =====================================================

if not DATA_PATH.exists():

    st.error(
        f"Dataset not found:\n{DATA_PATH}"
    )

    st.stop()


# =====================================================
# LOAD DATASET
# =====================================================

try:

    df = pd.read_csv(DATA_PATH)

except Exception as e:

    st.error(
        f"Error loading dataset: {e}"
    )

    st.stop()


# =====================================================
# CLEAN COLUMN NAMES
# =====================================================

df.columns = (
    df.columns
    .str.strip()
)


# =====================================================
# CHECK TARGET
# =====================================================

if "loan_status" not in df.columns:

    st.error(
        "❌ 'loan_status' column was not found "
        "in your dataset."
    )

    st.write(
        "Available columns:"
    )

    st.write(
        list(df.columns)
    )

    st.stop()


# =====================================================
# CLEAN TEXT DATA
# =====================================================

for column in df.select_dtypes(
    include=["object"]
).columns:

    df[column] = (
        df[column]
        .astype(str)
        .str.strip()
    )


# =====================================================
# REMOVE UNNECESSARY COLUMNS
# =====================================================

columns_to_remove = [
    "loan_id",
    "Indian_Name"
]


for column in columns_to_remove:

    if column in df.columns:

        df.drop(
            column,
            axis=1,
            inplace=True
        )


# =====================================================
# FEATURES / TARGET
# =====================================================

X = df.drop(
    "loan_status",
    axis=1
)

y = df["loan_status"]


# =====================================================
# COLUMN TYPES
# =====================================================

categorical_columns = X.select_dtypes(
    include=["object"]
).columns.tolist()


numeric_columns = X.select_dtypes(
    exclude=["object"]
).columns.tolist()


# =====================================================
# DISPLAY DATASET INFORMATION
# =====================================================

st.subheader("📊 Dataset Information")


col1, col2, col3 = st.columns(3)


with col1:

    st.metric(
        "Total Records",
        len(df)
    )


with col2:

    st.metric(
        "Features",
        len(X.columns)
    )


with col3:

    st.metric(
        "Target",
        "loan_status"
    )


st.divider()


# =====================================================
# PREPROCESSOR
# =====================================================

preprocessor = ColumnTransformer(

    transformers=[

        (
            "categorical",

            OneHotEncoder(
                handle_unknown="ignore"
            ),

            categorical_columns
        ),

        (
            "numeric",

            "passthrough",

            numeric_columns
        )

    ]
)


# =====================================================
# RANDOM FOREST
# =====================================================

classifier = RandomForestClassifier(

    n_estimators=100,

    random_state=42,

    class_weight="balanced"
)


# =====================================================
# PIPELINE
# =====================================================

loan_model = Pipeline(

    steps=[

        (
            "preprocessor",
            preprocessor
        ),

        (
            "classifier",
            classifier
        )

    ]
)


# =====================================================
# TRAIN / TEST SPLIT
# =====================================================

try:

    X_train, X_test, y_train, y_test = train_test_split(

        X,

        y,

        test_size=0.20,

        random_state=42,

        stratify=y

    )

except ValueError:

    X_train, X_test, y_train, y_test = train_test_split(

        X,

        y,

        test_size=0.20,

        random_state=42

    )


# =====================================================
# TRAIN MODEL
# =====================================================

with st.spinner(
    "Training Random Forest model..."
):

    loan_model.fit(
        X_train,
        y_train
    )


# =====================================================
# PREDICTION
# =====================================================

y_pred = loan_model.predict(
    X_test
)


# =====================================================
# ACCURACY
# =====================================================

accuracy = accuracy_score(
    y_test,
    y_pred
)


# =====================================================
# MODEL PERFORMANCE
# =====================================================

st.subheader(
    "🎯 Model Performance"
)


col1, col2, col3 = st.columns(3)


with col1:

    st.metric(
        "Accuracy",
        f"{accuracy * 100:.2f}%"
    )


with col2:

    st.metric(
        "Training Records",
        len(X_train)
    )


with col3:

    st.metric(
        "Testing Records",
        len(X_test)
    )


st.divider()


# =====================================================
# CLASSIFICATION REPORT
# =====================================================

st.subheader(
    "📋 Classification Report"
)


report = classification_report(

    y_test,

    y_pred,

    output_dict=True,

    zero_division=0
)


report_df = pd.DataFrame(
    report
).transpose()


st.dataframe(

    report_df,

    use_container_width=True,

    hide_index=True
)


st.divider()


# =====================================================
# CONFUSION MATRIX
# =====================================================

st.subheader(
    "🔢 Confusion Matrix"
)


matrix = confusion_matrix(
    y_test,
    y_pred
)


matrix_df = pd.DataFrame(
    matrix
)


st.dataframe(

    matrix_df,

    use_container_width=True,

    hide_index=True
)


st.divider()


# =====================================================
# MODEL DETAILS
# =====================================================

st.subheader(
    "🤖 Model Details"
)


st.write(
    "Algorithm: Random Forest Classifier"
)

st.write(
    "Number of Trees: 100"
)

st.write(
    "Random State: 42"
)

st.write(
    "Categorical Encoding: One Hot Encoding"
)

st.write(
    f"Training Samples: {len(X_train)}"
)

st.write(
    f"Testing Samples: {len(X_test)}"
)


st.success(
    "✅ Model evaluation completed successfully."
)