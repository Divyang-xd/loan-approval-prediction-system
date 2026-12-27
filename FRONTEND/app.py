import streamlit as st


# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="Loan Approval Prediction System",
    page_icon="🏦",
    layout="wide"
)


# ==========================================================
# SESSION STATE
# ==========================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "role" not in st.session_state:
    st.session_state.role = ""


# ==========================================================
# LOGOUT FUNCTION
# ==========================================================

def logout():

    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.role = ""

    st.rerun()


# ==========================================================
# LOGIN PAGE
# ==========================================================

if not st.session_state.logged_in:

    login_page = st.Page(
        "login.py",
        title="Login",
        icon="🔐"
    )

    register_page = st.Page(
        "register.py",
        title="Register",
        icon="📝"
    )

    login_navigation = st.navigation(
        [
            login_page,
            register_page
        ],
        position="sidebar"
    )

    login_navigation.run()

    st.stop()


# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.title("🏦 Loan System")

    st.divider()

    st.write(
        f"👤 **{st.session_state.username}**"
    )

    role = st.session_state.role.lower()

    if role == "admin":

        st.success("👑 Admin")

    else:

        st.info("👤 User")

    st.divider()

    if st.button(
        "🚪 Logout",
        use_container_width=True
    ):

        logout()


# ==========================================================
# COMMON PAGES
# ==========================================================

home = st.Page(
    "views/home.py",
    title="Home",
    icon="🏠"
)


prediction = st.Page(
    "views/loan_prediction.py",
    title="Loan Prediction",
    icon="🎯"
)


history = st.Page(
    "views/prediction_history.py",
    title="Prediction History",
    icon="📜"
)


about = st.Page(
    "views/About.py",
    title="About Us",
    icon="ℹ️"
)


contact = st.Page(
    "views/Contact.py",
    title="Contact",
    icon="📞"
)


# ==========================================================
# ADMIN PAGES
# ==========================================================

dashboard = st.Page(
    "views/dashboard.py",
    title="Dashboard",
    icon="📊"
)


dataset = st.Page(
    "views/dataset.py",
    title="Dataset",
    icon="📁"
)


eda = st.Page(
    "views/eda_insights.py",
    title="EDA & Insights",
    icon="📈"
)


evaluation = st.Page(
    "views/model_evaluation.py",
    title="Model Evaluation",
    icon="🤖"
)


# ==========================================================
# ADMIN NAVIGATION
# ==========================================================

if role == "admin":

    pages = [

        home,

        prediction,

        dashboard,

        history,

        dataset,

        eda,

        evaluation,

        about,

        contact

    ]


# ==========================================================
# USER NAVIGATION
# ==========================================================

else:

    pages = [

        home,

        prediction,

        history,

        about,

        contact

    ]


# ==========================================================
# CREATE NAVIGATION
# ==========================================================

pg = st.navigation(
    pages,
    position="sidebar"
)


# ==========================================================
# RUN PAGE
# ==========================================================

pg.run()