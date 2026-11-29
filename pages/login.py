import streamlit as st
from database.database import login_user

st.title("Welcome Back")
st.write("Login to your account.")

with st.form("login_form"):

    email = st.text_input("Email Address")

    password = st.text_input(
        "Password",
        type="password"
    )

    submit = st.form_submit_button("Login")

if submit:
    if not email or not password:
        st.error("Please fill all fields.")

    else:
        user=login_user(email,password)
        if user:
            st.session_state["logged_in"]=True
            st.session_state["user_name"]=user[1]
            st.success("login successfull")
            st.rerun()
        else:
            st.error("Invalid email or password")
