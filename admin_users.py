import streamlit as st
import pandas as pd
import os
from auth import USER_CSV, AUTH_LOG_CSV, ADMIN_USERNAME, delete_user

def admin_users_page():
    if st.session_state.get("role") != "admin":
        st.error("Access denied. Admin privileges required.")
        return

    st.title("🛠️ Manage Accounts & Auth Logs")

    if not os.path.exists(USER_CSV):
        st.info("No `users.csv` found yet.")
        return

    users_df = pd.read_csv(USER_CSV, dtype=str).fillna("")
    st.subheader("Registered Accounts (`users.csv`)")
    st.dataframe(users_df.drop(columns=["password"], errors="ignore"), use_container_width=True)

    st.divider()
    st.subheader("🗑️ Delete a Student Account")

    removable_users = [u for u in users_df["username"].tolist() if u != ADMIN_USERNAME]
    if not removable_users:
        st.info("No student accounts available to delete.")
    else:
        selected_user = st.selectbox("Select username to remove", removable_users)
        if st.button("Delete Selected Account", type="primary"):
            ok, msg = delete_user(selected_user)
            if ok:
                st.success(msg)
                st.rerun()
            else:
                st.error(msg)

    st.divider()
    st.subheader("🕒 Sign Up & Login History (`auth_logs.csv`)")
    if os.path.exists(AUTH_LOG_CSV):
        logs_df = pd.read_csv(AUTH_LOG_CSV, dtype=str).fillna("")
        st.dataframe(logs_df.iloc[::-1], use_container_width=True)
        if st.button("Clear All Auth Logs"):
            pd.DataFrame(columns=["timestamp", "username", "event", "role", "status"]).to_csv(AUTH_LOG_CSV, index=False)
            st.success("Auth logs cleared.")
            st.rerun()
    else:
        st.info("No `auth_logs.csv` found yet.")
