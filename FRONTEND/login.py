import streamlit as st
import sqlite3
import hashlib
from pathlib import Path


# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="Login - Loan Approval System",
    page_icon="🔐",
    layout="centered"
)


# ==========================================================
# DATABASE PATH
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = BASE_DIR / "loan_approval.db"


# ==========================================================
# DATABASE CONNECTION
# ==========================================================

def get_connection():

    return sqlite3.connect(
        DB_PATH
    )


# ==========================================================
# CREATE USERS TABLE
# ==========================================================

def create_users_table():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS app_users (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            username TEXT UNIQUE NOT NULL,

            password TEXT NOT NULL,

            role TEXT NOT NULL DEFAULT 'user',

            created_at TIMESTAMP
                DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()

    conn.close()


# ==========================================================
# PASSWORD HASH
# ==========================================================

def hash_password(password):

    return hashlib.sha256(
        password.encode("utf-8")
    ).hexdigest()


# ==========================================================
# CREATE DEFAULT ADMIN
# ==========================================================

def create_default_admin():

    conn = get_connection()

    cursor = conn.cursor()

    admin_password = hash_password(
        "admin123"
    )

    try:

        cursor.execute("""
            INSERT INTO app_users
            (username, password, role)

            VALUES (?, ?, ?)
        """, (
            "admin",
            admin_password,
            "admin"
        ))

        conn.commit()

    except sqlite3.IntegrityError:

        # Admin already exists
        pass

    conn.close()


# ==========================================================
# REGISTER USER
# ==========================================================

def register_user(username, password):

    username = username.strip().lower()

    if not username:

        return False, "Please enter a username."


    if not password:

        return False, "Please enter a password."


    if len(username) < 3:

        return False, (
            "Username must contain at least 3 characters."
        )


    if len(password) < 6:

        return False, (
            "Password must contain at least 6 characters."
        )


    password_hash = hash_password(
        password
    )


    conn = get_connection()

    cursor = conn.cursor()


    try:

        cursor.execute("""
            INSERT INTO app_users
            (username, password, role)

            VALUES (?, ?, 'user')
        """, (
            username,
            password_hash
        ))

        conn.commit()

        conn.close()

        return True, (
            "Account created successfully!"
        )


    except sqlite3.IntegrityError:

        conn.close()

        return False, (
            "Username already exists. "
            "Please choose another username."
        )


    except Exception as e:

        conn.close()

        return False, str(e)


# ==========================================================
# LOGIN USER
# ==========================================================

def login_user(username, password):

    username = username.strip().lower()

    password_hash = hash_password(
        password
    )


    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute("""
        SELECT username, role

        FROM app_users

        WHERE username = ?
        AND password = ?
    """, (
        username,
        password_hash
    ))


    result = cursor.fetchone()

    conn.close()


    if result:

        return {
            "username": result[0],
            "role": result[1]
        }


    return None


# ==========================================================
# INITIALIZE DATABASE
# ==========================================================

create_users_table()

create_default_admin()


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
# IF ALREADY LOGGED IN
# ==========================================================

if st.session_state.logged_in:

    st.success(
        f"✅ Logged in as "
        f"{st.session_state.username}"
    )

    st.info(
        "Use the sidebar to access the application."
    )

    st.stop()


# ==========================================================
# LOGIN HEADER
# ==========================================================

st.title("🔐 Login")

st.subheader(
    "Loan Approval Prediction System"
)

st.write(
    "Login to access the application."
)


st.divider()


# ==========================================================
# LOGIN / REGISTER TABS
# ==========================================================

login_tab, register_tab = st.tabs(
    [
        "🔓 Login",
        "📝 Register"
    ]
)


# ==========================================================
# LOGIN TAB
# ==========================================================

with login_tab:

    st.subheader(
        "Login to your account"
    )


    login_username = st.text_input(
        "Username",
        key="login_username",
        placeholder="Enter username"
    )


    login_password = st.text_input(
        "Password",
        key="login_password",
        type="password",
        placeholder="Enter password"
    )


    login_button = st.button(
        "🔓 Login",
        key="login_button",
        type="primary",
        use_container_width=True
    )


    if login_button:

        if (
            not login_username.strip()
            or not login_password
        ):

            st.warning(
                "⚠️ Please enter username "
                "and password."
            )

        else:

            user = login_user(
                login_username,
                login_password
            )


            if user:

                # ------------------------------------------
                # SAVE LOGIN SESSION
                # ------------------------------------------

                st.session_state.logged_in = True

                st.session_state.username = (
                    user["username"]
                )

                st.session_state.role = (
                    user["role"]
                )


                st.success(
                    "✅ Login successful!"
                )


                st.rerun()


            else:

                st.error(
                    "❌ Invalid username or password."
                )


# ==========================================================
# REGISTER TAB
# ==========================================================

with register_tab:

    st.subheader(
        "Create a new user account"
    )


    st.info(
        "New accounts are created as "
        "**User** accounts."
    )


    register_username = st.text_input(
        "Create Username",
        key="register_username",
        placeholder="Enter username"
    )


    register_password = st.text_input(
        "Create Password",
        key="register_password",
        type="password",
        placeholder="Minimum 6 characters"
    )


    confirm_password = st.text_input(
        "Confirm Password",
        key="confirm_password",
        type="password",
        placeholder="Enter password again"
    )


    register_button = st.button(
        "📝 Create Account",
        key="register_button",
        type="primary",
        use_container_width=True
    )


    if register_button:

        username = register_username.strip()


        # ----------------------------------------------
        # EMPTY CHECK
        # ----------------------------------------------

        if not username:

            st.warning(
                "⚠️ Please enter a username."
            )

        elif not register_password:

            st.warning(
                "⚠️ Please enter a password."
            )

        # ----------------------------------------------
        # PASSWORD LENGTH
        # ----------------------------------------------

        elif len(register_password) < 6:

            st.error(
                "❌ Password must contain "
                "at least 6 characters."
            )

        # ----------------------------------------------
        # PASSWORD MATCH
        # ----------------------------------------------

        elif register_password != confirm_password:

            st.error(
                "❌ Passwords do not match."
            )

        # ----------------------------------------------
        # REGISTER
        # ----------------------------------------------

        else:

            success, message = register_user(
                username,
                register_password
            )


            if success:

                st.success(
                    "✅ " + message
                )

                st.info(
                    "You can now go to the "
                    "**Login** tab and login."
                )


            else:

                st.error(
                    "❌ " + message
                )


