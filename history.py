import streamlit as st
import pandas as pd
import os
from datetime import datetime

HISTORY_CSV = "predictions.csv"

def init_history_csv():
    if not os.path.exists(HISTORY_CSV):
        cols = [
            "timestamp", "username", "IQ", "Prev_Sem_Result", "CGPA",
            "Academic_Performance", "Internship_Experience",
            "Extra_Curricular_Score", "Communication_Skills",
            "Projects_Completed", "Probability", "Prediction"
        ]
        pd.DataFrame(columns=cols).to_csv(HISTORY_CSV, index=False)

def save_prediction(username, raw_inputs_dict, probability, prediction):
    init_history_csv()
    df = pd.read_csv(HISTORY_CSV)
    record = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "username": username,
        **raw_inputs_dict,
        "Probability": round(probability * 100, 2),
        "Prediction": "Placed" if prediction == 1 else "Not Placed"
    }
    df = pd.concat([df, pd.DataFrame([record])], ignore_index=True)
    df.to_csv(HISTORY_CSV, index=False)

def history_page():
    init_history_csv()
    st.title("📜 Prediction History & Career Report")

    df = pd.read_csv(HISTORY_CSV)
    user_df = df[df["username"] == st.session_state.username]

    if user_df.empty:
        st.info("No predictions recorded yet. Run a prediction first!")
        return

    st.subheader(f"Past Attempts for {st.session_state.username}")
    st.dataframe(user_df.drop(columns=["username"]), use_container_width=True)

    latest = user_df.iloc[-1]
    report_text = f"""STUDENT PLACEMENT READINESS REPORT
Generated on: {latest['timestamp']}
Student Username: {latest['username']}
----------------------------------------
ACADEMIC & SKILL PROFILE
- IQ Score: {latest['IQ']}
- Previous Semester Result: {latest['Prev_Sem_Result']}
- CGPA: {latest['CGPA']}
- Academic Performance: {latest['Academic_Performance']}/10
- Internship Experience: {latest['Internship_Experience']}
- Extra Curricular Score: {latest['Extra_Curricular_Score']}/10
- Communication Skills: {latest['Communication_Skills']}/10
- Projects Completed: {latest['Projects_Completed']}
----------------------------------------
PREDICTION OUTCOME
- Status: {latest['Prediction']}
- Placement Probability: {latest['Probability']}%
"""
    st.download_button(
        label="📄 Download Latest Career Readiness Report (.txt)",
        data=report_text,
        file_name=f"{st.session_state.username}_placement_report.txt",
        mime="text/plain",
        use_container_width=True
    )
