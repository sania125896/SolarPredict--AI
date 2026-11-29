import streamlit as st
from database import create_database, signup_user, login_user


def authentication_page():
    create_database()

    st.title("SolarPredict AI")
    st.subheader("User Authentication")

    choice = st.selectbox("Select Option", ["Login", "Sign Up"])

    if choice == "Sign Up":
        st.subheader("Create New Account")

        username = st.text_input("Enter Username")
        password = st.text_input("Enter Password", type="password")

        if st.button("Sign Up"):
            if username.strip() and password:
                if signup_user(username.strip(), password):
                    st.success("Account created successfully!")
                else:
                    st.error("Username already exists.")
            else:
                st.warning("Please enter username and password.")

    else:
        st.subheader("User Login")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            if login_user(username.strip(), password):
                st.session_state["logged_in"] = True
                st.session_state["username"] = username.strip()
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid username or password.")