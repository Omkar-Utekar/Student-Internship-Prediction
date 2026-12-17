import streamlit as st
import pandas as pd
import os
from datetime import datetime

REVIEWS_CSV = "reviews.csv"

def init_reviews_csv():
    if not os.path.exists(REVIEWS_CSV):
        df = pd.DataFrame(columns=["timestamp", "username", "rating", "feedback"])
        df.to_csv(REVIEWS_CSV, index=False)

def reviews_page():
    init_reviews_csv()
    st.title("⭐ Student Reviews & Ratings")
    st.write("Share your experience with the Student Placement Predictor and see what peers say.")

    df = pd.read_csv(REVIEWS_CSV)

    # Summary Metrics
    col1, col2 = st.columns(2)
    if df.empty:
        col1.metric("Average Rating", "No ratings yet")
        col2.metric("Total Reviews", "0")
    else:
        avg_rating = df["rating"].mean()
        col1.metric("Average Rating", f"{avg_rating:.1f} / 5.0 ⭐")
        col2.metric("Total Reviews", len(df))

    st.divider()

    # Submit Review Form
    st.subheader("✍️ Leave a Review")
    with st.form("review_form"):
        rating = st.select_slider(
            "Rate your experience (1 = Poor, 5 = Excellent)",
            options=[1, 2, 3, 4, 5],
            value=5
        )
        feedback = st.text_area("Write your feedback or suggestions...")
        if st.form_submit_button("Submit Review", use_container_width=True):
            if not feedback.strip():
                st.warning("Please write a short comment before submitting.")
            else:
                new_review = pd.DataFrame([{
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
                    "username": st.session_state.username,
                    "rating": int(rating),
                    "feedback": feedback.strip()
                }])
                df = pd.concat([df, new_review], ignore_index=True)
                df.to_csv(REVIEWS_CSV, index=False)
                st.success("✅ Thank you! Your review has been published.")
                st.rerun()

    st.divider()

    # Display Recent Reviews
    st.subheader("💬 Recent Student Feedback")
    if df.empty:
        st.info("Be the first student to leave a review!")
    else:
        for _, row in df.iloc[::-1].iterrows():
            stars = "⭐" * int(row["rating"])
            with st.container(border=True):
                st.markdown(f"**{row['username']}** &nbsp; {stars} &nbsp; *({row['timestamp']})*")
                st.write(row["feedback"])
