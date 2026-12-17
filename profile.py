import streamlit as st
import pandas as pd
import os
from auth import USER_CSV, hash_password, save_profile_image

def profile_page():
    st.title("👤 My Account & Profile Settings")

    df = pd.read_csv(USER_CSV, dtype=str).fillna("")
    user_idx = df[df["username"] == st.session_state.username].index

    if user_idx.empty:
        st.error("User record not found.")
        return

    idx = user_idx[0]
    user_data = df.loc[idx]

    # Top Profile Header with Logout Button on the right
    col1, col2, col3 = st.columns([1, 2.5, 1])
    with col1:
        pic_path = user_data["profile_pic"]
        if pic_path and os.path.exists(pic_path):
            st.image(pic_path, width=120)
        else:
            st.markdown("### 🧑‍🎓")
            st.caption("No photo uploaded")
    with col2:
        st.subheader(user_data["username"])
        st.write(f"**Role:** `{user_data['role']}`")
        st.write(f"**Email:** {user_data['email']}")
        st.write(f"**Contact:** {user_data['phone']}")
    with col3:
        if st.button("🚪 Logout", type="primary", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.session_state.role = "student"
            st.rerun()

    st.divider()

    # Section 1: Update Profile Picture, Email & Contact Number
    st.subheader("✏️ Edit Profile Details")
    with st.form("update_profile_form"):
        updated_email = st.text_input("Email Address", value=user_data["email"])
        updated_phone = st.text_input("Contact Number", value=user_data["phone"])
        new_pic = st.file_uploader("Change Profile Image", type=["png", "jpg", "jpeg"])

        if st.form_submit_button("Save Profile Changes", use_container_width=True):
            if not updated_email.strip() or "@" not in updated_email:
                st.warning("Please enter a valid email address.")
            elif not updated_phone.strip():
                st.warning("Contact number cannot be empty.")
            else:
                df.at[idx, "email"] = updated_email.strip()
                df.at[idx, "phone"] = updated_phone.strip()
                if new_pic is not None:
                    new_path = save_profile_image(st.session_state.username, new_pic)
                    df.at[idx, "profile_pic"] = new_path
                df.to_csv(USER_CSV, index=False)
                st.success("✅ Profile updated successfully!")
                st.rerun()

    st.divider()

    # Section 2: Change Password
    st.subheader("🔒 Change Password")
    with st.form("change_password_form"):
        current_pw = st.text_input("Current Password", type="password")
        new_pw = st.text_input("New Password", type="password")
        confirm_new_pw = st.text_input("Confirm New Password", type="password")

        if st.form_submit_button("Update Password", use_container_width=True):
            if hash_password(current_pw) != user_data["password"]:
                st.error("Current password is incorrect.")
            elif len(new_pw) < 6:
                st.warning("New password must be at least 6 characters long.")
            elif new_pw != confirm_new_pw:
                st.error("New passwords do not match.")
            else:
                df.at[idx, "password"] = hash_password(new_pw)
                df.to_csv(USER_CSV, index=False)
                st.success("✅ Password changed successfully!")
