import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# =====================================================
# PAGE TITLE
# =====================================================

st.title("📊 EDA & Insights")

st.write(
    "Exploratory Data Analysis of the Loan Approval Dataset"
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
# CLEAN TEXT VALUES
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
# SHOW DATASET INFORMATION
# =====================================================

st.subheader("📋 Dataset Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Records",
        len(df)
    )

with col2:
    st.metric(
        "Total Columns",
        len(df.columns)
    )

with col3:
    st.metric(
        "Missing Values",
        int(df.isnull().sum().sum())
    )


st.divider()


# =====================================================
# CHART 1
# LOAN STATUS PIE CHART
# =====================================================

st.subheader("🥧 1. Loan Approval Distribution")


if "loan_status" in df.columns:

    status_count = (
        df["loan_status"]
        .value_counts()
    )

    fig, ax = plt.subplots(
        figsize=(7, 5)
    )

    ax.pie(
        status_count.values,
        labels=status_count.index,
        autopct="%1.1f%%",
        startangle=90
    )

    ax.set_title(
        "Loan Approved vs Rejected"
    )

    st.pyplot(fig)

    plt.close(fig)

else:

    st.warning(
        "loan_status column not found."
    )


st.divider()


# =====================================================
# CHART 2
# EDUCATION VS LOAN STATUS
# =====================================================

st.subheader(
    "📊 2. Education vs Loan Status"
)


if (
    "education" in df.columns
    and "loan_status" in df.columns
):

    education_status = pd.crosstab(
        df["education"],
        df["loan_status"]
    )

    st.bar_chart(
        education_status
    )

else:

    st.warning(
        "Required columns not found."
    )


st.divider()


# =====================================================
# CHART 3
# SELF EMPLOYED VS LOAN STATUS
# =====================================================

st.subheader(
    "📊 3. Self Employed vs Loan Status"
)


if (
    "self_employed" in df.columns
    and "loan_status" in df.columns
):

    employment_status = pd.crosstab(
        df["self_employed"],
        df["loan_status"]
    )

    st.bar_chart(
        employment_status
    )

else:

    st.warning(
        "Required columns not found."
    )


st.divider()


# =====================================================
# CHART 4
# LOAN TERM VS LOAN STATUS
# =====================================================

st.subheader(
    "📊 4. Loan Term vs Loan Status"
)

if (
    "loan_term" in df.columns
    and "loan_status" in df.columns
):

    loan_term_status = pd.crosstab(
        df["loan_term"],
        df["loan_status"]
    )

    st.bar_chart(
        loan_term_status
    )

else:

    st.warning(
        "Required columns not found."
    )

# =====================================================
# CHART 5
# CIBIL SCORE HISTOGRAM
# =====================================================

st.subheader(
    "📈 5. CIBIL Score Distribution"
)


if "cibil_score" in df.columns:

    cibil = pd.to_numeric(
        df["cibil_score"],
        errors="coerce"
    ).dropna()

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    ax.hist(
        cibil,
        bins=20,
        edgecolor="black"
    )

    ax.set_title(
        "Distribution of CIBIL Scores"
    )

    ax.set_xlabel(
        "CIBIL Score"
    )

    ax.set_ylabel(
        "Number of Applicants"
    )

    st.pyplot(fig)

    plt.close(fig)

else:

    st.warning(
        "cibil_score column not found."
    )


st.divider()


# =====================================================
# CHART 6
# ANNUAL INCOME HISTOGRAM
# =====================================================

st.subheader(
    "📈 6. Annual Income Distribution"
)


if "income_annum" in df.columns:

    income = pd.to_numeric(
        df["income_annum"],
        errors="coerce"
    ).dropna()

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    ax.hist(
        income,
        bins=20,
        edgecolor="black"
    )

    ax.set_title(
        "Distribution of Annual Income"
    )

    ax.set_xlabel(
        "Annual Income"
    )

    ax.set_ylabel(
        "Number of Applicants"
    )

    st.pyplot(fig)

    plt.close(fig)

else:

    st.warning(
        "income_annum column not found."
    )


st.divider()


# =====================================================
# CHART 7
# INCOME VS LOAN AMOUNT
# =====================================================

st.subheader(
    "🔵 7. Annual Income vs Loan Amount"
)


if (
    "income_annum" in df.columns
    and "loan_amount" in df.columns
):

    income = pd.to_numeric(
        df["income_annum"],
        errors="coerce"
    )

    loan_amount = pd.to_numeric(
        df["loan_amount"],
        errors="coerce"
    )

    chart_data = pd.DataFrame({
        "income": income,
        "loan_amount": loan_amount
    }).dropna()


    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    ax.scatter(
        chart_data["income"],
        chart_data["loan_amount"],
        alpha=0.6
    )

    ax.set_title(
        "Annual Income vs Loan Amount"
    )

    ax.set_xlabel(
        "Annual Income"
    )

    ax.set_ylabel(
        "Loan Amount"
    )

    ax.grid(
        True,
        alpha=0.3
    )

    st.pyplot(fig)

    plt.close(fig)

else:

    st.warning(
        "Required columns not found."
    )


st.divider()


# =====================================================
# INSIGHTS
# =====================================================

st.subheader("💡 Key Insights")


if "loan_status" in df.columns:

    status = df["loan_status"].value_counts()

    total = len(df)

    for name, count in status.items():

        percentage = (
            count / total * 100
        )

        st.write(
            f"• **{name}:** "
            f"{count} applicants "
            f"({percentage:.2f}%)"
        )


if "cibil_score" in df.columns:

    cibil = pd.to_numeric(
        df["cibil_score"],
        errors="coerce"
    )

    st.write(
        f"• **Average CIBIL Score:** "
        f"{cibil.mean():.2f}"
    )


if "income_annum" in df.columns:

    income = pd.to_numeric(
        df["income_annum"],
        errors="coerce"
    )

    st.write(
        f"• **Average Annual Income:** "
        f"{income.mean():,.2f}"
    )


if "loan_amount" in df.columns:

    loan = pd.to_numeric(
        df["loan_amount"],
        errors="coerce"
    )

    st.write(
        f"• **Average Loan Amount:** "
        f"{loan.mean():,.2f}"
    )


st.divider()


# =====================================================
# DATA PREVIEW
# =====================================================

st.subheader("🔍 Dataset Preview")

st.dataframe(
    df.head(20),
    use_container_width=True,
    hide_index=True
)


st.success(
    "✅ EDA completed successfully."
)