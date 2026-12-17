import streamlit as st
import pandas as pd
import joblib
import os

def get_prob(model, scaler, features, profile_dict):
    df = pd.DataFrame({
        "IQ": [profile_dict["IQ"]],
        "Prev_Sem_Result": [profile_dict["Prev_Sem_Result"]],
        "CGPA": [profile_dict["CGPA"]],
        "Academic_Performance": [profile_dict["Academic_Performance"]],
        "Extra_Curricular_Score": [profile_dict["Extra_Curricular_Score"]],
        "Communication_Skills": [profile_dict["Communication_Skills"]],
        "Projects_Completed": [profile_dict["Projects_Completed"]],
        "Internship_Experience_No": [1 if profile_dict["Internship_Experience"] == "No" else 0],
        "Internship_Experience_Yes": [1 if profile_dict["Internship_Experience"] == "Yes" else 0]
    })
    for col in features:
        if col not in df.columns:
            df[col] = 0
    df = df[features]
    return float(model.predict_proba(scaler.transform(df))[0][1])

def skill_gap_page():
    model = joblib.load("placement_model.pkl")
    scaler = joblib.load("scaler.pkl")
    features = joblib.load("features.pkl")
    threshold = joblib.load("threshold.pkl")

    st.title("🎯 Personalized Skill Gap & What-If Simulator")
    st.write("Simulate improvements and see the exact steps required for your profile to get placed.")

    # Auto-load the student's latest saved prediction as default values if available
    defaults = {
        "IQ": 100, "Prev_Sem_Result": 7.0, "CGPA": 7.0,
        "Academic_Performance": 7, "Internship_Experience": "No",
        "Extra_Curricular_Score": 5, "Communication_Skills": 5,
        "Projects_Completed": 2
    }
    if os.path.exists("predictions.csv"):
        hist_df = pd.read_csv("predictions.csv")
        user_hist = hist_df[hist_df["username"] == st.session_state.username]
        if not user_hist.empty:
            latest = user_hist.iloc[-1]
            defaults.update({
                "IQ": int(latest["IQ"]),
                "Prev_Sem_Result": float(latest["Prev_Sem_Result"]),
                "CGPA": float(latest["CGPA"]),
                "Academic_Performance": int(latest["Academic_Performance"]),
                "Internship_Experience": str(latest["Internship_Experience"]),
                "Extra_Curricular_Score": int(latest["Extra_Curricular_Score"]),
                "Communication_Skills": int(latest["Communication_Skills"]),
                "Projects_Completed": int(latest["Projects_Completed"])
            })
            st.info("📌 Loaded your latest saved profile from Prediction History.")

    col1, col2 = st.columns(2)
    with col1:
        iq = st.slider("IQ", 50, 160, defaults["IQ"])
        prev_sem = st.slider("Previous Sem Result", 0.0, 10.0, defaults["Prev_Sem_Result"], 0.1)
        cgpa = st.slider("CGPA", 0.0, 10.0, defaults["CGPA"], 0.1)
        acad_perf = st.slider("Academic Performance", 0, 10, defaults["Academic_Performance"])
    with col2:
        intern_idx = 1 if defaults["Internship_Experience"] == "Yes" else 0
        internship = st.selectbox("Internship Experience", ["No", "Yes"], index=intern_idx)
        extra_curr = st.slider("Extra Curricular Score", 0, 10, defaults["Extra_Curricular_Score"])
        comm_skills = st.slider("Communication Skills", 0, 10, defaults["Communication_Skills"])
        projects = st.slider("Projects Completed", 0, 20, defaults["Projects_Completed"])

    current_profile = {
        "IQ": iq,
        "Prev_Sem_Result": prev_sem,
        "CGPA": cgpa,
        "Academic_Performance": acad_perf,
        "Internship_Experience": internship,
        "Extra_Curricular_Score": extra_curr,
        "Communication_Skills": comm_skills,
        "Projects_Completed": projects
    }

    current_prob = get_prob(model, scaler, features, current_profile)
    st.metric(
        "Current Placement Probability",
        f"{current_prob * 100:.2f}%",
        delta=f"{(current_prob - threshold) * 100:.2f}% vs cutoff ({threshold * 100:.0f}%)"
    )
    st.progress(min(max(current_prob, 0.0), 1.0))

    st.divider()
    st.subheader(f"💡 Personalized Action Plan for {st.session_state.username}")

    actions = []

    # 1. Internship Check (only shown if student has NOT completed an internship)
    if internship == "No":
        sim_profile = current_profile.copy()
        sim_profile["Internship_Experience"] = "Yes"
        new_prob = get_prob(model, scaler, features, sim_profile)
        gain = (new_prob - current_prob) * 100
        if gain > 0:
            actions.append((
                gain,
                f"**Complete an Internship:** You currently have no internship experience. "
                f"Completing one boosts your probability by **+{gain:.2f}%** (to **{new_prob * 100:.2f}%**)."
            ))

    # 2. Exact Communication Skills Gap Calculation
    if comm_skills < 10:
        needed_comm = None
        best_comm_prob = current_prob
        for target_comm in range(comm_skills + 1, 11):
            sim_profile = current_profile.copy()
            sim_profile["Communication_Skills"] = target_comm
            p = get_prob(model, scaler, features, sim_profile)
            if p >= threshold and needed_comm is None:
                needed_comm = target_comm
            best_comm_prob = p

        max_gain = (best_comm_prob - current_prob) * 100
        if current_prob < threshold and needed_comm is not None:
            points_needed = needed_comm - comm_skills
            actions.append((
                max_gain,
                f"**Improve Communication Skills by +{points_needed} points (from {comm_skills} → {needed_comm}/10):** "
                f"Reaching **{needed_comm}/10** alone is enough to push your profile past the placement cutoff!"
            ))
        elif comm_skills < 8 and max_gain > 0.5:
            target = min(comm_skills + 2, 10)
            sim_profile = current_profile.copy()
            sim_profile["Communication_Skills"] = target
            p_target = get_prob(model, scaler, features, sim_profile)
            gain_target = (p_target - current_prob) * 100
            actions.append((
                gain_target,
                f"**Boost Communication Skills (from {comm_skills} → {target}/10):** "
                f"Adding **+{target - comm_skills} points** increases your placement probability by **+{gain_target:.2f}%**."
            ))

    # 3. Exact Projects Completed Gap Calculation
    if projects < 10:
        needed_proj = None
        for target_proj in range(projects + 1, 16):
            sim_profile = current_profile.copy()
            sim_profile["Projects_Completed"] = target_proj
            p = get_prob(model, scaler, features, sim_profile)
            if p >= threshold:
                needed_proj = target_proj
                break

        if current_prob < threshold and needed_proj is not None:
            extra_projs = needed_proj - projects
            actions.append((
                (threshold - current_prob) * 100,
                f"**Build +{extra_projs} More Project(s) (from {projects} → {needed_proj}):** "
                f"Completing **{extra_projs} additional project(s)** brings your profile above the placement threshold."
            ))
        elif projects < 5:
            sim_profile = current_profile.copy()
            sim_profile["Projects_Completed"] = projects + 2
            p_proj = get_prob(model, scaler, features, sim_profile)
            gain_proj = (p_proj - current_prob) * 100
            if gain_proj > 0.5:
                actions.append((
                    gain_proj,
                    f"**Complete +2 More Projects (from {projects} → {projects + 2}):** "
                    f"Increases your placement probability by **+{gain_proj:.2f}%**."
                ))

    # 4. CGPA Improvement Impact
    if cgpa < 8.5:
        target_cgpa = min(round(cgpa + 0.5, 1), 10.0)
        sim_profile = current_profile.copy()
        sim_profile["CGPA"] = target_cgpa
        p_cgpa = get_prob(model, scaler, features, sim_profile)
        gain_cgpa = (p_cgpa - current_prob) * 100
        if gain_cgpa > 0.5:
            actions.append((
                gain_cgpa,
                f"**Raise CGPA by +0.5 (from {cgpa:.1f} → {target_cgpa:.1f}):** "
                f"Increases your placement probability by **+{gain_cgpa:.2f}%**."
            ))

    # Sort actions from highest impact to lowest impact
    actions.sort(key=lambda x: x[0], reverse=True)

    if current_prob >= threshold and not actions:
        st.success("🎉 Your profile already exceeds the placement cutoff with strong metrics across all areas!")
    elif actions:
        if current_prob >= threshold:
            st.success("✅ You are currently above the placement cutoff, but you can strengthen your odds further:")
        else:
            st.warning("⚠️ Your profile is currently below the placement cutoff. Focus on these highest-impact actions:")
        for _, text in actions:
            st.markdown(f"- {text}")
    else:
        st.info("Try adjusting multiple features together (e.g., CGPA + Communication + Projects) to reach the cutoff.")
