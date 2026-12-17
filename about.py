import streamlit as st

def about_page():
    st.title("ℹ️ About CampusHire AI & Developer")

    st.subheader("🎯 About the Application")
    st.write(
        "**CampusHire AI — Student Placement Predictor** is an end-to-end machine learning "
        "web application designed to help students evaluate their placement readiness, identify "
        "skill gaps, and simulate actionable improvements before campus recruitment drives."
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        with st.container(border=True):
            st.markdown("### 🧠 ML Engine")
            st.write("Powered by a calibrated Logistic Regression model trained on academic, internship, and soft-skill indicators.")
    with col2:
        with st.container(border=True):
            st.markdown("### 🎯 Actionable Insights")
            st.write("Calculates exact point improvements needed in Communication, Projects, and CGPA to clear placement cutoffs.")
    with col3:
        with st.container(border=True):
            st.markdown("### 📂 Placement Cell Ready")
            st.write("Supports bulk CSV student screening and cohort-wide placement analytics for administrators.")

    st.divider()

    st.subheader("👨‍💻 About Me")
    with st.container(border=True):
        st.markdown("### Developer Profile")
        st.write(
            "Hi! I built this platform to bridge the gap between academic preparation and campus placement expectations "
            "using data science and interactive web tools."
        )
        st.markdown(
            """
            - **Project:** Student Placement Prediction & Career Readiness System
            - **Tech Stack:** Python, Streamlit, Scikit-Learn, Pandas
            - **Core Features:** Role-Based Auth, What-If Skill Simulator, History Tracking, Batch CSV Screening
            """
        )
