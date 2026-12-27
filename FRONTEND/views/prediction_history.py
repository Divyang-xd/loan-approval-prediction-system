import streamlit as st
import requests
import pandas as pd


# ==========================================================
# PAGE
# ==========================================================

st.title("📜 Prediction History")

st.write(
    "View previous loan predictions."
)


BACKEND_URL = "http://127.0.0.1:5000"


# ==========================================================
# GET HISTORY
# ==========================================================

try:

    response = requests.get(
        f"{BACKEND_URL}/history",
        timeout=5
    )


    # Check HTTP status first
    if response.status_code != 200:

        st.error(
            f"Backend returned HTTP {response.status_code}"
        )

        st.code(response.text)

        st.stop()


    # Try JSON
    try:

        result = response.json()

    except ValueError:

        st.error(
            "Backend did not return valid JSON."
        )

        st.code(response.text)

        st.stop()


    # ======================================================
    # CHECK RESPONSE
    # ======================================================

    if not result.get("success", False):

        st.error(
            result.get(
                "error",
                "Unable to load prediction history"
            )
        )

        st.stop()


    history = result.get(
        "history",
        []
    )


    # ======================================================
    # DISPLAY
    # ======================================================

    if len(history) == 0:

        st.info(
            "📭 No prediction history available yet."
        )

    else:

        st.success(
            f"🟢 {len(history)} prediction(s) found."
        )


        df = pd.DataFrame(history)


        # Put prediction column first if available
        if "prediction" in df.columns:

            columns = ["prediction"] + [
                col
                for col in df.columns
                if col != "prediction"
            ]

            df = df[columns]


        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )


        # ==================================================
        # DOWNLOAD
        # ==================================================

        csv = df.to_csv(
            index=False
        )

        st.download_button(
            "⬇️ Download History",
            csv,
            "prediction_history.csv",
            "text/csv"
        )


    # ======================================================
    # CLEAR HISTORY
    # ======================================================

    st.divider()

    if len(history) > 0:

        if st.button(
            "🗑️ Clear Prediction History"
        ):

            delete_response = requests.delete(
                f"{BACKEND_URL}/history",
                timeout=5
            )


            if delete_response.status_code == 200:

                st.success(
                    "Prediction history cleared."
                )

                st.rerun()

            else:

                st.error(
                    "Unable to clear history."
                )


except requests.exceptions.ConnectionError:

    st.error(
        "🔴 Cannot connect to Flask backend."
    )

    st.info(
        "Make sure BACKEND/app.py is running."
    )


except requests.exceptions.Timeout:

    st.error(
        "🔴 Flask backend took too long to respond."
    )


except Exception as e:

    st.error(
        "Unexpected error:"
    )

    st.exception(e)