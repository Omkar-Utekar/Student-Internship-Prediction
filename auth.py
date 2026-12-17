import streamlit as st
import pandas as pd
import hashlib
import os
from datetime import datetime

USER_CSV = "users.csv"
AUTH_LOG_CSV = "auth_logs.csv"
PROFILE_DIR = "profile_pics"

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "Admin@123"  # Change to your private admin password

def hash_password(password):
    return hashlib.sha256(str.encode(password)).hexdigest()

def init_auth_log_csv():
    if not os.path.exists(AUTH_LOG_CSV):
        df = pd.DataFrame(columns=["timestamp", "username", "event", "role", "status"])
        df.to_csv(AUTH_LOG_CSV, index=False)

def log_auth_event(username, event, role="", status="SUCCESS"):
    init_auth_log_csv()
    df = pd.read_csv(AUTH_LOG_CSV, dtype=str).fillna("")
    new_row = pd.DataFrame([{
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "username": username.strip(),
        "event": event,
        "role": role,
        "status": status
    }])
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(AUTH_LOG_CSV, index=False)

def init_user_csv():
    os.makedirs(PROFILE_DIR, exist_ok=True)
    init_auth_log_csv()
    if not os.path.exists(USER_CSV):
        df = pd.DataFrame({
            "username": [ADMIN_USERNAME],
            "password": [hash_password(ADMIN_PASSWORD)],
            "role": ["admin"],
            "email": ["admin@college.edu"],
            "phone": ["0000000000"],
            "profile_pic": [""]
        })
        df.to_csv(USER_CSV, index=False)

def save_profile_image(username, uploaded_file):
    if uploaded_file is None:
        return ""
    os.makedirs(PROFILE_DIR, exist_ok=True)
    ext = uploaded_file.name.split(".")[-1]
    file_path = os.path.join(PROFILE_DIR, f"{username.strip()}.{ext}")
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return file_path

def add_user(username, password, email, phone, profile_file):
    df = pd.read_csv(USER_CSV, dtype=str).fillna("")
    clean_user = username.strip()
    if clean_user.lower() in df["username"].str.lower().values:
        log_auth_event(clean_user, "SIGNUP", role="student", status="FAILED_DUPLICATE")
        return False

    pic_path = save_profile_image(clean_user, profile_file)

    new_user = pd.DataFrame({
        "username": [clean_user],
        "password": [hash_password(password)],
        "role": ["student"],
        "email": [email.strip()],
        "phone": [phone.strip()],
        "profile_pic": [pic_path]
    })
    df = pd.concat([df, new_user], ignore_index=True)
    df.to_csv(USER_CSV, index=False)
    log_auth_event(clean_user, "SIGNUP", role="student", status="SUCCESS")
    return True

def verify_user(username, password):
    df = pd.read_csv(USER_CSV, dtype=str).fillna("")
    clean_user = username.strip()
    hashed_pw = hash_password(password)
    match = df[(df["username"] == clean_user) & (df["password"] == hashed_pw)]
    if not match.empty:
        role = match.iloc[0]["role"]
        log_auth_event(clean_user, "LOGIN", role=role, status="SUCCESS")
        return True, role
    log_auth_event(clean_user, "LOGIN", role="", status="FAILED")
    return False, None

def delete_user(username):
    clean_user = username.strip()
    if clean_user == ADMIN_USERNAME:
        return False, "Cannot delete the main admin account."

    if not os.path.exists(USER_CSV):
        return False, "users.csv not found."

    df = pd.read_csv(USER_CSV, dtype=str).fillna("")
    target = df[df["username"] == clean_user]
    if target.empty:
        return False, "User not found."

    pic_path = target.iloc[0].get("profile_pic", "")
    if pic_path and os.path.exists(pic_path):
        os.remove(pic_path)

    df = df[df["username"] != clean_user]
    df.to_csv(USER_CSV, index=False)
    return True, f"Deleted account '{clean_user}'."

def auth_page():
    init_user_csv()
    st.title("🎓 Student Placement Predictor")
    st.write("Please log in or create a student account to access the system.")

    tab1, tab2 = st.tabs(["🔑 Login", "📝 Student Sign Up"])

    with tab1:
        with st.form("login_form"):
            login_user = st.text_input("Username")
            login_pass = st.text_input("Password", type="password")
            if st.form_submit_button("Login", use_container_width=True):
                valid, role = verify_user(login_user, login_pass)
                if valid:
                    st.session_state.logged_in = True
                    st.session_state.username = login_user.strip()
                    st.session_state.role = role
                    st.rerun()
                else:
                    st.error("Invalid username or password.")

    with tab2:
        with st.form("signup_form"):
            new_user = st.text_input("Choose a Username *")
            new_email = st.text_input("Email Address *")
            new_phone = st.text_input("Contact Number *")
            new_pass = st.text_input("Choose a Password *", type="password")
            confirm_pass = st.text_input("Confirm Password *", type="password")
            profile_pic = st.file_uploader("Upload Profile Picture (Optional)", type=["png", "jpg", "jpeg"])

            if st.form_submit_button("Create Student Account", use_container_width=True):
                if not new_user.strip() or not new_email.strip() or not new_phone.strip() or not new_pass:
                    st.warning("Please fill in all required (*) fields.")
                elif "@" not in new_email:
                    st.warning("Please enter a valid email address.")
                elif new_pass != confirm_pass:
                    st.error("Passwords do not match.")
                elif len(new_pass) < 6:
                    st.warning("Password must be at least 6 characters long.")
                elif add_user(new_user, new_pass, new_email, new_phone, profile_pic):
                    st.success("Student account created! Switch to the Login tab.")
                else:
                    st.error("Username already taken.")
