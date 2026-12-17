import streamlit as st
import pandas as pd
import joblib
import os

def analytics_and_model_page():
    model = joblib.load("placement_model.pkl")
    features = joblib.load("features.pkl")
    threshold = joblib.load("threshold.pkl")

    st.title("📊 Analytics & Model Insights")

    st.subheader("1. Feature Importance (Model Weights)")
    st.write("Positive values increase placement likelihood; negative values decrease it.")
    coef_df = pd.DataFrame({
        "Feature": features,
        "Weight": model.coef_[0]
    }).sort_values(by="Weight", ascending=False).reset_index(drop=True)

    st.dataframe(coef_df, use_container_width=True)
    st.caption(f"Decision Threshold Used: {threshold:.2f}")

    st.divider()

    st.subheader("2. Student Prediction Trends")
    if not os.path.exists("predictions.csv"):
        st.info("No prediction logs available yet.")
        return

    df = pd.read_csv("predictions.csv")
    if df.empty:
        st.info("No prediction logs available yet.")
        return

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Predictions Run", len(df))
    placed_rate = (df["Prediction"] == "Placed").mean() * 100
    col2.metric("Overall Placed Rate", f"{placed_rate:.1f}%")
    col3.metric("Average CGPA Tested", f"{df['CGPA'].mean():.2f}")

    st.write("**Placed vs. Not Placed Breakdown**")
    counts = df["Prediction"].value_counts()
    c1, c2 = st.columns(2)
    c1.metric("Placed", int(counts.get("Placed", 0)))
    c2.metric("Not Placed", int(counts.get("Not Placed", 0)))
