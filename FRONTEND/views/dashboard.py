import streamlit as st
import requests

st.title("📊 Dashboard")

st.write(
    "Loan Approval Prediction System statistics"
)


BACKEND_URL = "http://127.0.0.1:5000"


try:

    response = requests.get(
        f"{BACKEND_URL}/statistics",
        timeout=5
    )

    if response.status_code == 200:

        data = response.json()

        total = data.get("total", 0)

        approved = data.get("approved", 0)

        rejected = data.get("rejected", 0)

        approval_rate = data.get(
            "approval_rate",
            0
        )


        col1, col2, col3, col4 = st.columns(4)


        with col1:

            st.metric(
                "Total Applications",
                total
            )


        with col2:

            st.metric(
                "Approved",
                approved
            )


        with col3:

            st.metric(
                "Rejected",
                rejected
            )


        with col4:

            st.metric(
                "Approval Rate",
                f"{approval_rate}%"
            )


        st.divider()


        st.subheader("📈 Loan Approval Overview")


        col1, col2 = st.columns(2)


        # PIE CHART
        with col1:

            chart_data = {
                "Approved": approved,
                "Rejected": rejected
            }

            st.write("### Approval Status")

            st.bar_chart(chart_data)


        # APPROVAL RATE
        with col2:

            st.write("### Approval Rate")

            st.progress(
                min(
                    int(approval_rate),
                    100
                )
            )

            st.write(
                f"**{approval_rate}%** of applications are approved."
            )


        st.success(
            "🟢 Flask Backend Connected"
        )


    else:

        st.error(
            f"Flask returned HTTP {response.status_code}"
        )


except requests.exceptions.ConnectionError:

    st.error(
        "🔴 Flask backend is not running."
    )

    st.info(
        "Start BACKEND/app.py in your VS Code backend terminal."
    )


except requests.exceptions.Timeout:

    st.error(
        "🔴 Flask backend took too long to respond."
    )


except Exception as e:

    st.error(
        "Dashboard error"
    )

    st.write(e)