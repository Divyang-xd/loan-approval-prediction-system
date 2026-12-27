import streamlit as st
import requests


# Flask Backend URL
BACKEND_URL = "http://127.0.0.1:5000"


# Page title
st.title("🏦 Loan Approval Prediction System")

st.subheader("Welcome")

st.write(
    """
    An AI-powered system that predicts whether a loan
    application is likely to be Approved or Rejected.
    """
)

st.divider()


try:

    response = requests.get(
        f"{BACKEND_URL}/health",
        timeout=5
    )

    if response.status_code == 200:

        st.success("🟢 Flask Backend Connected")

    else:

        st.error(
            f"🔴 Flask Backend Error: {response.status_code}"
        )

except requests.exceptions.ConnectionError:

    st.error("🔴 Flask Backend is not connected.")

    st.info(
        "Please start BACKEND/app.py in another VS Code terminal."
    )

except requests.exceptions.Timeout:

    st.error("🔴 Flask Backend took too long to respond.")

except Exception as e:

    st.error("🔴 Backend connection error.")

    st.write(e)



st.subheader("📌 System Features")

col1, col2, col3 = st.columns(3)

with col1:

    st.info("🎯 Loan Prediction")

with col2:

    st.info("📊 Dashboard")

with col3:

    st.info("📋 Prediction History")


st.divider()


st.subheader("🤖 Machine Learning")

st.write(
    """
    The system uses a Machine Learning model to analyze
    applicant information such as income, loan amount,
    CIBIL score, assets and other details.
    """
)