import streamlit as st
from database.database import signup_user

st.title("Create Account")
st.write("Sign up to get started.")

with st.form("signup_form"):

    name = st.text_input("Full Name")

    email = st.text_input("Email Address")

    password = st.text_input(
        "Password",
        type="password"
    )

    confirm_password = st.text_input(
        "Confirm Password",
        type="password"
    )

    submit = st.form_submit_button("Sign Up")

    if submit:

        if not name or not email or not password or not confirm_password:
            st.error("Please fill all fields.")

        elif password != confirm_password:
            st.error("Passwords do not match.")

        else:
            result =signup_user(name,email,password)
            if result:
                st.session_state["logged_in"]=True
                st.session_state["user_name"]=name
                st.success("Account created successfully!")
                st.rerun()
            else:
                st.error("Email already exists. Please use another email.")


