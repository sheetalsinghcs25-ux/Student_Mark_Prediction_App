import streamlit as st
import pickle
import numpy as np
import pandas as pd
import os

# -------------------- LOAD CSS --------------------
def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# -------------------- SESSION --------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# -------------------- LOGIN --------------------
USERNAME = "admin"
PASSWORD = "1234"

# -------------------- LOAD MODEL --------------------
model = pickle.load(open("model.pkl", "rb"))

# -------------------- LOGIN PAGE --------------------
def login():
    st.markdown("<h1 style='text-align:center;'>🔐 Student Login</h1>", unsafe_allow_html=True)

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == USERNAME and password == PASSWORD:
            st.session_state.logged_in = True
            st.success("Login Successful")
        else:
            st.error("Invalid Credentials")

# -------------------- STUDENT DASHBOARD --------------------
def student_form():
    st.markdown("<h1 style='text-align:center;'>🎓 AI Student Analyzer</h1>", unsafe_allow_html=True)

    st.sidebar.title("📥 Enter Details")

    name = st.sidebar.text_input("Student Name")
    course = st.sidebar.text_input("Course")
    year = st.sidebar.selectbox("Year", ["1st Year", "2nd Year", "3rd Year", "4th Year"])

    hours = st.sidebar.slider("Study Hours", 0, 24)
    attendance = st.sidebar.slider("Attendance (%)", 0, 100)
    prev_marks = st.sidebar.slider("Previous Marks", 0, 100)

    goal = st.sidebar.number_input("🎯 Target Marks", 0, 100)

    # -------------------- PREDICT BUTTON --------------------
    if st.button("🚀 Predict Performance"):

        # Prediction
        data = np.array([[hours, attendance, prev_marks]])
        result = model.predict(data)[0]

        st.success(f"📊 Predicted Marks: {round(result,2)}")

        # ---------------- PROGRESS GRAPH ----------------
        st.subheader("📈 Progress Tracking")

        progress = pd.DataFrame({
            "Stage": ["Previous", "Predicted"],
            "Marks": [prev_marks, result]
        })

        st.line_chart(progress.set_index("Stage"))

        # ---------------- BAR CHART ----------------
        st.subheader("📊 Performance Analysis")

        chart_data = pd.DataFrame({
            "Category": ["Study Hours", "Attendance", "Previous Marks"],
            "Values": [hours, attendance, prev_marks]
        })

        st.bar_chart(chart_data.set_index("Category"))

        # ---------------- AI INSIGHTS ----------------
        st.subheader("🧠 AI Insights")

        if hours < 4 and attendance < 75:
            st.warning("Low study hours and attendance are affecting performance")
        elif prev_marks > 80:
            st.success("Strong academic background detected")
        else:
            st.info("Balanced performance, keep improving")

        # ---------------- PERFORMANCE CATEGORY ----------------
        st.subheader("📌 Performance Category")

        if result >= 85:
            st.success("🏆 Top Performer")
        elif result >= 60:
            st.info("👍 Average Performer")
        else:
            st.error("⚠️ Needs Improvement")

        # ---------------- ALERT ----------------
        if result < 40:
            st.error("🚨 High Risk Student")
        elif result < 60:
            st.warning("⚠️ Medium Risk")
        else:
            st.success("✅ Good Performance")

        # ---------------- GOAL CHECK ----------------
        if goal > 0:
            if result < goal:
                st.warning("❗ You need improvement to reach your goal")
            else:
                st.success("🎯 Goal Achieved!")

        # ---------------- SUGGESTIONS ----------------
        st.subheader("💡 Suggestions")

        if hours < 4:
            st.write("👉 Increase study hours")
        if attendance < 75:
            st.write("👉 Improve attendance")
        if prev_marks < 60:
            st.write("👉 Revise weak subjects")

        # ---------------- STUDY PLAN ----------------
        st.subheader("📅 Study Plan")

        if result < 60:
            st.write("📘 Study 5–6 hours daily")
            st.write("📘 Weekend revision")
            st.write("📘 Weekly mock test")
        else:
            st.write("👍 Maintain current routine")

        # ---------------- MOTIVATION ----------------
        st.subheader("🌟 Motivation")
        st.write("Consistency is the key to success 💪")

        # ---------------- SAVE DATA ----------------
        new_data = pd.DataFrame([[name, course, year, hours, attendance, prev_marks, result]],
                                columns=["Name","Course","Year","StudyHours","Attendance","PrevMarks","Predicted"])

        if not os.path.exists("records.csv"):
            new_data.to_csv("records.csv", index=False)
        else:
            new_data.to_csv("records.csv", mode='a', header=False, index=False)

        st.success("💾 Data Saved Successfully")

        # ---------------- DOWNLOAD REPORT ----------------
        report = f"""
Name: {name}
Course: {course}
Year: {year}
Predicted Marks: {round(result,2)}
"""

        st.download_button("📥 Download Report", report)

    # ---------------- TEACHER DASHBOARD ----------------
    st.sidebar.subheader("📊 Teacher Panel")

    if st.sidebar.button("View All Records"):
        if os.path.exists("records.csv"):
            df = pd.read_csv("records.csv")
            st.dataframe(df)
        else:
            st.warning("No data found")

    # ---------------- LOGOUT ----------------
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False

# -------------------- MAIN --------------------
if st.session_state.logged_in:
    student_form()
else:
    login()