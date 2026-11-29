import streamlit as st

st.set_page_config(
    page_title="My Application",
    page_icon="🔐",
    layout="centered"
)

if st.session_state.get("logged_in",False):
    dashboard=st.Page(
        "pages/dashboard.py",
        title="Dashboard"
    )
    pg=st.navigation([dashboard])

else:

    login = st.Page(
        "pages/login.py",
        title="Login"
    )

    signup = st.Page(
        "pages/signup.py",
        title="Sign Up"
        )

    pg = st.navigation([
        login,
        signup
    ])

pg.run()