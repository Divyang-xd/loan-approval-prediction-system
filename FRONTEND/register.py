import streamlit as st
import sqlite3
import hashlib

st.title("📝 Register")

username = st.text_input("Username")

password = st.text_input(
    "Password",
    type="password"
)

confirm_password = st.text_input(
    "Confirm Password",
    type="password"
)


if st.button(
    "📝 Create Account",
    type="primary",
    use_container_width=True
):

    username = username.strip()

    if not username:
        st.error("Please enter a username.")
        st.stop()

    if not password:
        st.error("Please enter a password.")
        st.stop()

    if password != confirm_password:
        st.error("Passwords do not match.")
        st.stop()

    if len(password) < 4:
        st.error("Password must be at least 4 characters.")
        st.stop()

    password_hash = hashlib.sha256(
        password.encode()
    ).hexdigest()

    conn = sqlite3.connect("loan_approval.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'user'
        )
    """)

    try:

        cursor.execute(
            """
            INSERT INTO users
            (username, password, role)
            VALUES (?, ?, ?)
            """,
            (
                username,
                password_hash,
                "user"
            )
        )

        conn.commit()

        st.success(
            "✅ Account created successfully!"
        )

        st.info(
            "Now go to Login and enter your username and password."
        )

    except sqlite3.IntegrityError:

        st.error(
            "❌ Username already exists."
        )

    finally:

        conn.close()