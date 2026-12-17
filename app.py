import streamlit as st
import pandas as pd
import base64
import os
from auth import auth_page, USER_CSV
from predictor import predict_page
from simulator import skill_gap_page
from history import history_page
from profile import profile_page
from reviews import reviews_page
from about import about_page
from batch import batch_predict_page
from admin_users import admin_users_page
from analytics import analytics_and_model_page

st.set_page_config(
    page_title="CampusHire AI | Student Placement Portal",
    page_icon="🎓",
    layout="wide"
)

def get_avatar_html(username):
    if os.path.exists(USER_CSV):
        df = pd.read_csv(USER_CSV, dtype=str).fillna("")
        user_row = df[df["username"] == username]
        if not user_row.empty:
            pic_path = user_row.iloc[0]["profile_pic"]
            if pic_path and os.path.exists(pic_path):
                ext = pic_path.split(".")[-1].lower()
                mime = "image/png" if ext == "png" else "image/jpeg"
                with open(pic_path, "rb") as f:
                    b64 = base64.b64encode(f.read()).decode()
                return f'<img src="data:{mime};base64,{b64}" style="width:36px;height:36px;border-radius:50%;object-fit:cover;border:2px solid #fff;"/>'
    return '<span style="font-size:20px;">👤</span>'

# Top Website Header using st.html (prevents raw HTML code blocks)
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""
if "role" not in st.session_state:
    st.session_state.role = "student"

if st.session_state.logged_in:
    avatar_html = get_avatar_html(st.session_state.username)
    right_box = f"""
    <div class="header-user">
        {avatar_html}
        <span class="header-username">{st.session_state.username}</span>
        <span class="role-badge">{st.session_state.role}</span>
    </div>
    """
else:
    right_box = '<div class="header-user"><span>🔒 Guest Portal</span></div>'

st.html(f"""
<style>
.site-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    background: linear-gradient(90deg, #1e3a8a 0%, #2563eb 100%);
    color: white;
    padding: 14px 20px;
    border-radius: 12px;
    margin-bottom: 14px;
    font-family: sans-serif;
    box-sizing: border-box;
    width: 100%;
}}
.header-brand {{
    font-size: 20px;
    font-weight: 700;
    line-height: 1.25;
}}
.header-sub {{
    font-size: 12px;
    color: #dbeafe;
    line-height: 1.3;
    margin-top: 2px;
}}
.header-user {{
    background: rgba(255, 255, 255, 0.18);
    padding: 6px 14px 6px 8px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 600;
    display: inline-flex;
    align-items: center;
    gap: 8px;
    color: white;
    max-width: 100%;
    box-sizing: border-box;
}}
.header-username {{
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    max-width: 180px;
}}
.role-badge {{
    background: #facc15;
    color: #1e293b;
    padding: 2px 8px;
    border-radius: 999px;
    font-size: 10px;
    text-transform: uppercase;
    font-weight: 700;
    white-space: nowrap;
    flex-shrink: 0;
}}
@media (max-width: 600px) {{
    .site-header {{
        flex-direction: column;
        align-items: flex-start;
        padding: 14px 16px;
    }}
    .header-brand {{
        font-size: 18px;
    }}
    .header-user {{
        align-self: flex-end;
    }}
    .header-username {{
        max-width: 145px;
    }}
}}
</style>
<div class="site-header">
    <div>
        <div class="header-brand">🎓 CampusHire AI</div>
        <div class="header-sub">Intelligent Student Placement &amp; Career Readiness Portal</div>
    </div>
    {right_box}
</div>
""")

# Left Sidebar Navigation (Nothing below About Me!)
if not st.session_state.logged_in:
    pg = st.navigation([st.Page(auth_page, title="Login / Sign Up", icon="🔑")])
else:
    student_pages = [
        st.Page(predict_page, title="Placement Predictor", icon="🎓"),
        st.Page(skill_gap_page, title="Skill Gap Simulator", icon="🎯"),
        st.Page(history_page, title="Prediction History", icon="📜"),
        st.Page(profile_page, title="My Account", icon="👤"),
        st.Page(reviews_page, title="Reviews & Ratings", icon="⭐"),
        st.Page(about_page, title="About Me", icon="ℹ️"),
    ]
    admin_pages = [
        st.Page(batch_predict_page, title="Batch CSV Predictor", icon="📂"),
        st.Page(analytics_and_model_page, title="Analytics & Model Info", icon="📊"),
        st.Page(admin_users_page, title="Manage Users & Logs", icon="🛠️"),
    ]

    if st.session_state.role == "admin":
        pg = st.navigation({
            "Student Tools": student_pages,
            "Placement Cell (Admin)": admin_pages
        })
    else:
        pg = st.navigation({"Student Tools": student_pages})

pg.run()

# Website Footer
st.html("""
<div style="margin-top:50px;padding:16px;text-align:center;border-top:1px solid #e2e8f0;color:#64748b;font-size:13px;font-family:sans-serif;">
    © 2026 <strong>CampusHire AI</strong> — Student Placement Prediction System | Built with Streamlit & Machine Learning
</div>
<div style="margin-top:50px;padding:16px;text-align:center;border-top:1px solid #e2e8f0;color:#64748b;font-size:13px;font-family:sans-serif;">
    © 2026 Created By Vishvambhar Pashte
</div>
""")
