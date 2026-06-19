import streamlit as st
import pickle
import pandas as pd
from utils import get_suggestions

# Load model
model = pickle.load(open("model/model.pkl", "rb"))

st.set_page_config(
    page_title="Placement Predictor",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      .main-title {
        font-size: 2.2rem;
        font-weight: 800;
        letter-spacing: 0.2px;
      }
      .card {
        padding: 1rem;
        border-radius: 14px;
        background: rgba(255, 255, 255, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.12);
      }
      .section-title {
        font-size: 1.1rem;
        font-weight: 700;
        margin-bottom: 0.75rem;
      }
      div[data-testid="stButton"] > button {
        font-weight: 700;
      }
      /* Hide Streamlit deploy button */
      div[data-testid="stDeployButton"] { display: none; }
      /* Fallback for other possible selectors */
      button[aria-label*="Deploy"] { display: none; }
      a[href*="deploy"] { display: none; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="main-title">🎓 Student Placement Prediction System</div>', unsafe_allow_html=True)


st.markdown("### Enter Student Details")

# Inputs
cgpa = st.slider("CGPA", 0.0, 10.0, 7.0)
aptitude = st.slider("Aptitude Score", 0, 100, 70)
communication = st.slider("Communication Skills", 0, 100, 70)
internship = st.selectbox("Internship Experience (0 = No, 1 = Yes)", [0, 1])
attendance = st.slider("Attendance (%)", 0, 100, 75)
technical = st.slider("Technical Skills", 0, 100, 70)
backlogs = st.number_input("Backlogs", 0, 10, 0)
projects = st.slider("Projects Completed", 0, 5, 1)

if st.button("🔍 Predict Placement Chances"):

    # Convert input to DataFrame (FIXES warning)
    input_data = pd.DataFrame([{
        "cgpa": cgpa,
        "aptitude": aptitude,
        "communication": communication,
        "internship": internship,
        "attendance": attendance,
        "technical": technical,
        "backlogs": backlogs,
        "projects": projects
    }])

    # Prediction probabilities
    probs = model.predict_proba(input_data)

    # Handle edge case (single class model)
    if probs.shape[1] == 1:
        prob = probs[0][0] * 100
    else:
        prob = probs[0][1] * 100

    st.subheader(f"📊 Placement Probability: {prob:.2f}%")

    # Suggestions
    data_dict = {
        "technical": technical,
        "projects": projects,
        "communication": communication,
        "aptitude": aptitude
    }

    suggestions = get_suggestions(data_dict)

    st.subheader("📌 Suggestions to Improve:")
    if suggestions:
        for s in suggestions:
            st.write("✔", s)
    else:
        st.success("Great! You are well prepared 🚀")

    # Simple decision output
    if prob >= 75:
        st.success("🎉 High chances of placement!")
    elif prob >= 50:
        st.warning("⚠ Moderate chances. Improve weak areas.")
    else:
        st.error("❌ Low chances. Focus on improvement.")