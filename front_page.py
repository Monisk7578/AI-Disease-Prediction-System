import streamlit as st

# -------------- PAGE CONFIG --------------
st.set_page_config(page_title="Welcome - AI Disease Predictor", layout="centered")

# -------------- HEADER --------------
st.markdown("""
    <h1 style='text-align: center; color: #2E86C1;'>👤 Welcome to AI Disease Predictor</h1>
    <p style='text-align: center; font-size: 18px; color: #555;'>Please enter your basic information to continue.</p>
""", unsafe_allow_html=True)

st.markdown("---")

# -------------- USER INFO FORM --------------
with st.form("user_info_form"):
    name = st.text_input("👨 Full Name")
    mobile = st.text_input("📞 Mobile Number", max_chars=10, placeholder="Enter 10-digit number")
    age = st.number_input("🎂 Age", min_value=1, max_value=120, step=1)

    submitted = st.form_submit_button("Continue to Diagnosis")

# -------------- VALIDATION AFTER SUBMIT --------------
if submitted:
    if not name or not mobile:
        st.warning("⚠️ Please fill in all fields.")
    elif not mobile.isdigit() or len(mobile) != 10:
        st.warning("📵 Please enter a valid 10-digit mobile number.")
    else:
        st.success("✅ Info submitted! Proceeding to Disease Predictor.")
        st.session_state["user_name"] = name
        st.session_state["user_mobile"] = mobile
        st.session_state["user_age"] = age
        st.switch_page("pages/app.py")  # Replace with correct path if needed
