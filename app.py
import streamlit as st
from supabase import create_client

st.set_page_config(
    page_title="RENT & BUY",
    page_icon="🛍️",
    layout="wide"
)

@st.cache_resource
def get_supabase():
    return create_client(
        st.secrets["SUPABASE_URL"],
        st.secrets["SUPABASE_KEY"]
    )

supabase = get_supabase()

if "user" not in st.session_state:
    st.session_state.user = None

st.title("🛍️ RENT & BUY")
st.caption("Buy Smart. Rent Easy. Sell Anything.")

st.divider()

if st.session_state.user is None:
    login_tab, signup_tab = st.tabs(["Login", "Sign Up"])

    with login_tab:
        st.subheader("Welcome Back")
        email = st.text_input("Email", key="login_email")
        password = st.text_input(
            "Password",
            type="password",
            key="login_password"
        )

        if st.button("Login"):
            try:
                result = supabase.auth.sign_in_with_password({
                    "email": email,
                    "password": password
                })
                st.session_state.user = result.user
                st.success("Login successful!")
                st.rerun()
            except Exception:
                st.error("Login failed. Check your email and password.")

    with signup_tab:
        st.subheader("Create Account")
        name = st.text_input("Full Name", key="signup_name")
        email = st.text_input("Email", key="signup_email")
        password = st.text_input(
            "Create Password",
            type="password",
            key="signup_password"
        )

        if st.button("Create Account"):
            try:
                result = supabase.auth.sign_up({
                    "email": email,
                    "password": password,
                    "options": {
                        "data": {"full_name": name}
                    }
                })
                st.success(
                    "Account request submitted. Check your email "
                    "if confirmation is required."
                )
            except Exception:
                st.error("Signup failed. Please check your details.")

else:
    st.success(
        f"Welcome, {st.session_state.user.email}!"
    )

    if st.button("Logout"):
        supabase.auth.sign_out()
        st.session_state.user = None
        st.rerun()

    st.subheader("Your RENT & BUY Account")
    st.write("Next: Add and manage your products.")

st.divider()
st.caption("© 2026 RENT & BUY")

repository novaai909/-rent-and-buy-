
import streamlit as st
from supabase import create_client

st.set_page_config(
    page_title="RENT & BUY",
    page_icon="🛍️",
    layout="wide"
)

@st.cache_resource
def get_supabase():
    return create_client(
        st.secrets["SUPABASE_URL"],
        st.secrets["SUPABASE_KEY"]
    )

supabase = get_supabase()

if "user" not in st.session_state:
    st.session_state.user = None

st.title("🛍️ RENT & BUY")
st.caption("Buy Smart. Rent Easy. Sell Anything.")

st.divider()

if st.session_state.user is None:
    login_tab, signup_tab = st.tabs(["Login", "Sign Up"])

    with login_tab:
        st.subheader("Welcome Back")
        email = st.text_input("Email", key="login_email")
        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login"):
            try:
                result = supabase.auth.sign_in_with_password({
                    "email": email,
                    "password": password
                })
                st.session_state.user = result.user
                st.success("Login successful!")
                st.rerun()
            except Exception:
                st.error("Login failed. Check your email and password.")

    with signup_tab:
        st.subheader("Create Account")
        name = st.text_input("Full Name", key="signup_name")
        email = st.text_input("Email", key="signup_email")
        password = st.text_input(
            "Create Password",
            type="password",
            key="signup_password"
        )

        if st.button("Create Account"):
            try:
                result = supabase.auth.sign_up({
                    "email": email,
                    "password": password,
                    "options": {
                        "data": {"full_name": name}
                    }
                })
                st.success(
                    "Account request submitted. Check your email "
                    "if confirmation is required."
                )
            except Exception:
                st.error("Signup failed. Please check your details.")

else:
    st.success(
        f"Welcome, {st.session_state.user.email}!"
    )

    if st.button("Logout"):
        supabase.auth.sign_out()
        st.session_state.user = None
        st.rerun()

    st.subheader("Your RENT & BUY Account")
    st.write("Next: Add and manage your products.")

st.divider()
st.caption("© 2026 RENT & BUY")
