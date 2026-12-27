import streamlit as st
import requests


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Loan Prediction",
    page_icon="💰",
    layout="wide"
)


# ============================================================
# FLASK BACKEND URL
# ============================================================

BACKEND_URL = "http://127.0.0.1:5000"


# ============================================================
# LOAN TYPE INFORMATION
# ============================================================

LOAN_TYPE_INFO = {

    "Home Loan": {
        "icon": "🏠",
        "min_cibil": 650,
        "max_income_ratio": 8,
        "recommended_term": "10–20 years",
        "default_term": 15,
        "purpose": "Purchase or construction of a house",
        "risk": "Medium"
    },

    "Car Loan": {
        "icon": "🚗",
        "min_cibil": 600,
        "max_income_ratio": 6,
        "recommended_term": "3–7 years",
        "default_term": 5,
        "purpose": "Purchase of a new or used vehicle",
        "risk": "Medium"
    },

    "Education Loan": {
        "icon": "🎓",
        "min_cibil": 550,
        "max_income_ratio": 10,
        "recommended_term": "5–10 years",
        "default_term": 7,
        "purpose": "Higher education and related expenses",
        "risk": "Medium"
    },

    "Business Loan": {
        "icon": "💼",
        "min_cibil": 650,
        "max_income_ratio": 5,
        "recommended_term": "3–7 years",
        "default_term": 5,
        "purpose": "Starting or expanding a business",
        "risk": "High"
    },

    "Personal Loan": {
        "icon": "👤",
        "min_cibil": 700,
        "max_income_ratio": 4,
        "recommended_term": "1–5 years",
        "default_term": 3,
        "purpose": "Personal and emergency expenses",
        "risk": "High"
    },

    "Agriculture Loan": {
        "icon": "🌾",
        "min_cibil": 550,
        "max_income_ratio": 8,
        "recommended_term": "1–7 years",
        "default_term": 5,
        "purpose": "Agricultural and farming activities",
        "risk": "Medium"
    },

    "Medical Loan": {
        "icon": "🏥",
        "min_cibil": 550,
        "max_income_ratio": 6,
        "recommended_term": "1–5 years",
        "default_term": 3,
        "purpose": "Medical treatment and healthcare expenses",
        "risk": "Medium"
    },

    "Marriage Loan": {
        "icon": "💍",
        "min_cibil": 600,
        "max_income_ratio": 4,
        "recommended_term": "1–5 years",
        "default_term": 3,
        "purpose": "Marriage and wedding-related expenses",
        "risk": "High"
    }
}


# ============================================================
# PAGE TITLE
# ============================================================

st.title("💰 Loan Approval Prediction")

st.caption(
    "Enter applicant details to predict whether the loan application "
    "will be approved or rejected."
)

st.divider()


# ============================================================
# LOAN TYPE SELECTION
# ============================================================

st.subheader("🏦 Select Loan Type")

loan_type = st.selectbox(
    "Loan Type",
    list(LOAN_TYPE_INFO.keys()),
    index=0
)

loan_info = LOAN_TYPE_INFO[loan_type]


# ============================================================
# LOAN TYPE INFORMATION
# ============================================================

st.info(
    f"{loan_info['icon']} **{loan_type}** — {loan_info['purpose']}"
)

info_col1, info_col2, info_col3, info_col4 = st.columns(4)

with info_col1:
    st.metric(
        "Minimum CIBIL",
        loan_info["min_cibil"]
    )

with info_col2:
    st.metric(
        "Max Loan / Income",
        f"{loan_info['max_income_ratio']}×"
    )

with info_col3:
    st.metric(
        "Recommended Term",
        loan_info["recommended_term"]
    )

with info_col4:
    st.metric(
        "Risk Level",
        loan_info["risk"]
    )


st.divider()


# ============================================================
# APPLICATION FORM
# ============================================================

st.subheader("📝 Applicant Details")

with st.form("loan_prediction_form"):

    # --------------------------------------------------------
    # BASIC INFORMATION
    # --------------------------------------------------------

    st.markdown("### 👤 Basic Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        applicant_name = st.text_input(
            "Applicant Name",
            placeholder="Enter applicant name"
        )

    with col2:
        gender = st.selectbox(
            "Gender",
            ["Male", "Female"]
        )

    with col3:
        no_of_dependents = st.number_input(
            "Number of Dependents",
            min_value=0,
            max_value=20,
            value=0,
            step=1
        )


    # --------------------------------------------------------
    # EDUCATION & EMPLOYMENT
    # --------------------------------------------------------

    st.markdown("### 🎓 Education & Employment")

    col1, col2 = st.columns(2)

    with col1:
        education = st.selectbox(
            "Education",
            [
                "Graduate",
                "Not Graduate"
            ]
        )

    with col2:
        self_employed = st.selectbox(
            "Self Employed",
            [
                "Yes",
                "No"
            ]
        )


    # --------------------------------------------------------
    # FINANCIAL INFORMATION
    # --------------------------------------------------------

    st.markdown("### 💵 Financial Information")

    col1, col2 = st.columns(2)

    with col1:
        income_annum = st.number_input(
            "Annual Income (₹)",
            min_value=0.0,
            value=500000.0,
            step=10000.0,
            format="%.2f"
        )

    with col2:
        loan_amount = st.number_input(
            "Loan Amount (₹)",
            min_value=0.0,
            value=2000000.0,
            step=10000.0,
            format="%.2f"
        )


    # --------------------------------------------------------
    # LOAN TERM
    # --------------------------------------------------------

    st.markdown("### 📅 Loan Duration")

    # Default loan term is already stored in YEARS
    default_years = loan_info["default_term"]

    loan_term_years = st.number_input(
        "Loan Term (Years)",
        min_value=1,
        max_value=30,
        value=default_years,
        step=1,
        help="Enter the loan repayment period in years."
    )

    # Convert YEARS → MONTHS
    loan_term = loan_term_years * 12

    st.caption(
        f"Selected term: **{loan_term_years} years = {loan_term} months**"
    )


    # --------------------------------------------------------
    # CREDIT SCORE
    # --------------------------------------------------------

    st.markdown("### 📊 Credit Information")

    cibil_score = st.number_input(
        "CIBIL Score",
        min_value=300,
        max_value=900,
        value=700,
        step=1,
        help="CIBIL score range: 300–900"
    )


    # --------------------------------------------------------
    # ASSET INFORMATION
    # --------------------------------------------------------

    st.markdown("### 🏠 Asset Information")

    col1, col2 = st.columns(2)

    with col1:
        residential_assets_value = st.number_input(
            "Residential Assets Value (₹)",
            min_value=0.0,
            value=0.0,
            step=10000.0,
            format="%.2f"
        )

        commercial_assets_value = st.number_input(
            "Commercial Assets Value (₹)",
            min_value=0.0,
            value=0.0,
            step=10000.0,
            format="%.2f"
        )

    with col2:
        luxury_assets_value = st.number_input(
            "Luxury Assets Value (₹)",
            min_value=0.0,
            value=0.0,
            step=10000.0,
            format="%.2f"
        )

        bank_asset_value = st.number_input(
            "Bank Asset Value (₹)",
            min_value=0.0,
            value=0.0,
            step=10000.0,
            format="%.2f"
        )


    # --------------------------------------------------------
    # SUBMIT
    # --------------------------------------------------------

    st.divider()

    submitted = st.form_submit_button(
        "🔮 Predict Loan Approval",
        use_container_width=True
    )


# ============================================================
# PREDICTION
# ============================================================

if submitted:

    # --------------------------------------------------------
    # VALIDATION
    # --------------------------------------------------------

    if not applicant_name.strip():

        st.error("❌ Please enter the applicant name.")

        st.stop()


    if income_annum <= 0:

        st.error("❌ Annual income must be greater than 0.")

        st.stop()


    if loan_amount <= 0:

        st.error("❌ Loan amount must be greater than 0.")

        st.stop()


    # --------------------------------------------------------
    # PREPARE DATA
    # --------------------------------------------------------

    data = {

        "applicant_name": applicant_name.strip(),

        "gender": gender,

        "no_of_dependents": int(
            no_of_dependents
        ),

        "education": education,

        "self_employed": self_employed,

        "income_annum": float(
            income_annum
        ),

        "loan_amount": float(
            loan_amount
        ),

        # IMPORTANT:
        # Backend receives MONTHS
        "loan_term": int(
            loan_term
        ),

        "cibil_score": int(
            cibil_score
        ),

        "residential_assets_value": float(
            residential_assets_value
        ),

        "commercial_assets_value": float(
            commercial_assets_value
        ),

        "luxury_assets_value": float(
            luxury_assets_value
        ),

        "bank_asset_value": float(
            bank_asset_value
        ),

        "loan_type": loan_type
    }


    # --------------------------------------------------------
    # SEND REQUEST TO FLASK
    # --------------------------------------------------------

    with st.spinner("🔄 Analyzing loan application..."):

        try:

            response = requests.post(
                f"{BACKEND_URL}/predict",
                json=data,
                timeout=30
            )


            # ------------------------------------------------
            # SUCCESS
            # ------------------------------------------------

            if response.status_code == 200:

                result = response.json()


                if result.get("success"):

                    prediction = result.get(
                        "prediction",
                        "Unknown"
                    )

                    probability = float(
                        result.get(
                            "probability",
                            0
                        )
                    )

                    reason = result.get(
                        "reason",
                        "No reason provided."
                    )


                    # ========================================
                    # RESULT
                    # ========================================

                    st.divider()

                    st.subheader("🎯 Prediction Result")


                    # Determine probability display
                    probability_percent = probability * 100


                    # ----------------------------------------
                    # Prediction message
                    # ----------------------------------------

                    if prediction.lower() == "approved":

                        st.success(
                            "✅ LOAN APPROVED"
                        )

                    else:

                        st.error(
                            "❌ LOAN REJECTED"
                        )


                    # ----------------------------------------
                    # Metrics
                    # ----------------------------------------

                    result_col1, result_col2, result_col3 = st.columns(3)

                    with result_col1:

                        st.metric(
                            "Loan Type",
                            loan_type
                        )

                    with result_col2:

                        st.metric(
                            "Prediction",
                            prediction
                        )

                    with result_col3:

                        st.metric(
                            "Confidence",
                            f"{probability_percent:.2f}%"
                        )


                    # ----------------------------------------
                    # Reason
                    # ----------------------------------------

                    st.markdown("### 💡 Decision Reason")

                    st.info(reason)


                    # ----------------------------------------
                    # Application Summary
                    # ----------------------------------------

                    st.markdown(
                        "### 📋 Application Summary"
                    )

                    summary_col1, summary_col2 = st.columns(2)

                    with summary_col1:

                        st.write(
                            f"**Applicant:** {applicant_name}"
                        )

                        st.write(
                            f"**Loan Type:** {loan_type}"
                        )

                        st.write(
                            f"**Annual Income:** ₹{income_annum:,.2f}"
                        )

                        st.write(
                            f"**Loan Amount:** ₹{loan_amount:,.2f}"
                        )

                    with summary_col2:

                        st.write(
                            f"**Loan Term:** "
                            f"{loan_term_years} years "
                            f"({loan_term} months)"
                        )

                        st.write(
                            f"**CIBIL Score:** {cibil_score}"
                        )

                        st.write(
                            f"**Education:** {education}"
                        )

                        st.write(
                            f"**Self Employed:** {self_employed}"
                        )


                    # ----------------------------------------
                    # Loan Type Rules
                    # ----------------------------------------

                    st.markdown(
                        "### 🏦 Loan Type Criteria"
                    )

                    rule_col1, rule_col2, rule_col3 = st.columns(3)

                    with rule_col1:

                        st.write(
                            f"**Minimum CIBIL:** "
                            f"{loan_info['min_cibil']}"
                        )

                    with rule_col2:

                        st.write(
                            f"**Maximum Loan/Income:** "
                            f"{loan_info['max_income_ratio']}×"
                        )

                    with rule_col3:

                        st.write(
                            f"**Recommended Term:** "
                            f"{loan_info['recommended_term']}"
                        )


                    st.caption(
                        "⚠️ The displayed loan-type criteria are "
                        "project/demo rules and are not official "
                        "bank eligibility criteria."
                    )


                else:

                    st.error(
                        result.get(
                            "error",
                            "Prediction failed."
                        )
                    )


            # ------------------------------------------------
            # SERVER ERROR
            # ------------------------------------------------

            elif response.status_code == 500:

                st.error(
                    "❌ Flask returned HTTP 500. "
                    "Please check the Flask terminal for the error."
                )

                try:

                    error_data = response.json()

                    if error_data.get("error"):

                        st.warning(
                            error_data["error"]
                        )

                except Exception:

                    pass


            # ------------------------------------------------
            # BAD REQUEST
            # ------------------------------------------------

            elif response.status_code == 400:

                try:

                    error_data = response.json()

                    st.error(
                        f"❌ {error_data.get('error', 'Invalid data.')}"
                    )

                except Exception:

                    st.error(
                        "❌ Invalid application data."
                    )


            # ------------------------------------------------
            # OTHER HTTP ERROR
            # ------------------------------------------------

            else:

                st.error(
                    f"❌ Backend returned HTTP "
                    f"{response.status_code}"
                )

                try:

                    st.code(
                        response.text
                    )

                except Exception:

                    pass


        # ----------------------------------------------------
        # FLASK NOT RUNNING
        # ----------------------------------------------------

        except requests.exceptions.ConnectionError:

            st.error(
                "🔴 Cannot connect to Flask backend."
            )

            st.info(
                "Please start Flask using:\n\n"
                "cd BACKEND\n"
                "python app.py"
            )


        # ----------------------------------------------------
        # TIMEOUT
        # ----------------------------------------------------

        except requests.exceptions.Timeout:

            st.error(
                "⏱️ Flask backend took too long to respond."
            )


        # ----------------------------------------------------
        # OTHER ERROR
        # ----------------------------------------------------

        except Exception as e:

            st.error(
                f"❌ Unexpected error: {str(e)}"
            )