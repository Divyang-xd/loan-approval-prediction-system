import streamlit as st
import pandas as pd
from pathlib import Path


st.title("📁 Dataset")

st.write(
    "Loan Approval Dataset"
)

st.divider()

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    BASE_DIR
    / "data"
    / "loan_approval_dataset.csv"
)


if not DATA_PATH.exists():

    st.error("❌ Dataset not found.")

    st.write("The application is looking for:")

    st.code(
        str(DATA_PATH)
    )

    st.stop()


df = pd.read_csv(DATA_PATH)


df.columns = (
    df.columns
    .str.strip()
)

st.subheader("📊 Dataset Overview")


col1, col2, col3, col4 = st.columns(4)


with col1:

    st.metric(
        "Total Records",
        df.shape[0]
    )


with col2:

    st.metric(
        "Total Columns",
        df.shape[1]
    )


with col3:

    st.metric(
        "Approved",
        int(
            (
                df["loan_status"]
                .astype(str)
                .str.strip()
                .str.lower()
                == "approved"
            ).sum()
        )
    )


with col4:

    st.metric(
        "Rejected",
        int(
            (
                df["loan_status"]
                .astype(str)
                .str.strip()
                .str.lower()
                == "rejected"
            ).sum()
        )
    )


st.divider()


st.subheader("📋 Dataset Preview")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)


st.divider()


st.subheader("🔎 Dataset Information")


col1, col2 = st.columns(2)


with col1:

    st.write("**Rows:**", df.shape[0])

    st.write("**Columns:**", df.shape[1])

    st.write(
        "**Missing Values:**",
        int(
            df.isnull()
            .sum()
            .sum()
        )
    )


with col2:

    st.write(
        "**Target Column:** loan_status"
    )

    st.write(
        "**Approved Loans:**",
        int(
            (
                df["loan_status"]
                .str.strip()
                .str.lower()
                == "approved"
            ).sum()
        )
    )

    st.write(
        "**Rejected Loans:**",
        int(
            (
                df["loan_status"]
                .str.strip()
                .str.lower()
                == "rejected"
            ).sum()
        )
    )


st.divider()

st.subheader("📑 Dataset Columns")

for column in df.columns:

    st.write(
        "•",
        column
    )


st.divider()


st.subheader("📈 Statistical Summary")

st.dataframe(
    df.describe(
        include="all"
    ),
    use_container_width=True
)


st.divider()


st.download_button(
    label="⬇️ Download Dataset",

    data=df.to_csv(
        index=False
    ),

    file_name="loan_approval_dataset.csv",

    mime="text/csv"
)