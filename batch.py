import streamlit as st
import pandas as pd
import joblib

def batch_predict_page():
    model = joblib.load("placement_model.pkl")
    scaler = joblib.load("scaler.pkl")
    features = joblib.load("features.pkl")
    threshold = joblib.load("threshold.pkl")

    st.title("📂 Batch Student Placement Predictor")
    st.write("Upload a CSV file containing student records to predict placement outcomes in bulk.")

    sample_df = pd.DataFrame({
        "Student_Name": ["Aarav", "Priya"],
        "IQ": [110, 95],
        "Prev_Sem_Result": [8.2, 6.5],
        "CGPA": [8.4, 6.8],
        "Academic_Performance": [8, 6],
        "Internship_Experience": ["Yes", "No"],
        "Extra_Curricular_Score": [7, 4],
        "Communication_Skills": [8, 5],
        "Projects_Completed": [4, 1]
    })
    st.download_button(
        "⬇️ Download Sample Input CSV Template",
        data=sample_df.to_csv(index=False),
        file_name="sample_students.csv",
        mime="text/csv"
    )

    uploaded_file = st.file_uploader("Upload Student CSV", type=["csv"])
    if uploaded_file is not None:
        raw_df = pd.read_csv(uploaded_file)
        proc_df = raw_df.copy()

        if "Internship_Experience" in proc_df.columns:
            proc_df["Internship_Experience_No"] = (proc_df["Internship_Experience"] == "No").astype(int)
            proc_df["Internship_Experience_Yes"] = (proc_df["Internship_Experience"] == "Yes").astype(int)

        for col in features:
            if col not in proc_df.columns:
                proc_df[col] = 0
        X = proc_df[features]

        probs = model.predict_proba(scaler.transform(X))[:, 1]
        raw_df["Placement_Probability_%"] = (probs * 100).round(2)
        raw_df["Predicted_Status"] = ["Placed" if p >= threshold else "Not Placed" for p in probs]

        st.subheader("Batch Prediction Results")
        st.dataframe(raw_df, use_container_width=True)

        st.download_button(
            "📥 Download Predictions CSV",
            data=raw_df.to_csv(index=False),
            file_name="batch_placement_results.csv",
            mime="text/csv",
            use_container_width=True
        )
