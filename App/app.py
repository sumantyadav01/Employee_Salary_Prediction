# ==========================================
# Employee Salary Prediction Using ML
# Streamlit Web Application
# ==========================================

import streamlit as st
import pandas as pd
import joblib

from utils import prepare_input, predict_salary


# -------------------------------
# Page Configuration
# -------------------------------

st.set_page_config(
    page_title="Employee Salary Prediction",
    page_icon="💼",
    layout="wide"
)


# -------------------------------
# Load CSS
# -------------------------------

with open("App/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )


# -------------------------------
# Load Saved Files
# -------------------------------

model = joblib.load("salary_model.pkl")

label_encoders = joblib.load("label_encoders.pkl")

feature_columns = joblib.load("feature_columns.pkl")


# -------------------------------
# Page Title
# -------------------------------

st.markdown(
    "<h1 class='main-title'>💼 Employee Salary Prediction System</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p class='sub-title'>Predict Employee Salary Using Machine Learning</p>",
    unsafe_allow_html=True
)

st.divider()
# -------------------------------
# Sidebar
# -------------------------------

st.sidebar.title("📌 Project Information")

st.sidebar.info(
    """
    **Project Name**
    
    Employee Salary Prediction Using Machine Learning

    **Algorithm**
    - Random Forest Regressor

    **Developer**
    - Sumant Kumar

    **Version**
    - 1.0
    """
)

st.sidebar.success("Model Loaded Successfully ✅")


# -------------------------------
# Employee Information
# -------------------------------

st.header("👨‍💼 Employee Information")

col1, col2 = st.columns(2)

with col1:

    age = st.number_input(
        "Age",
        min_value=18,
        max_value=65,
        value=25
    )

    gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    education = st.selectbox(
        "Education Level",
        [
            "High School",
            "Diploma",
            "Bachelor's",
            "Master's",
            "MBA",
            "PhD"
        ]
    )

    experience = st.number_input(
        "Years of Experience",
        min_value=0,
        max_value=40,
        value=2
    )

    performance = st.slider(
        "Performance Rating",
        1,
        5,
        3
    )

with col2:

    job_title = st.selectbox(
        "Job Title",
        [
            "Data Analyst",
            "Data Scientist",
            "Data Engineer",
            "Machine Learning Engineer",
            "Software Engineer",
            "Senior Software Engineer",
            "Full Stack Developer",
            "Frontend Developer",
            "Backend Developer",
            "DevOps Engineer",
            "Cloud Engineer",
            "Cyber Security Analyst",
            "QA Engineer",
            "Business Analyst",
            "Project Manager",
            "Product Manager",
            "HR Executive",
            "HR Manager",
            "Accountant",
            "Financial Analyst",
            "Sales Executive",
            "Sales Manager",
            "Marketing Executive",
            "Marketing Manager",
            "Operations Manager"
        ]
    )

    department = st.selectbox(
        "Department",
        [
            "IT",
            "Human Resources",
            "Finance",
            "Sales",
            "Marketing",
            "Operations",
            "Customer Support",
            "Administration",
            "Research & Development",
            "Quality Assurance"
        ]
    )

    city = st.selectbox(
        "City",
        [
            "Delhi",
            "Mumbai",
            "Bangalore",
            "Hyderabad",
            "Chennai",
            "Pune",
            "Kolkata",
            "Ahmedabad",
            "Jaipur",
            "Lucknow",
            "Chandigarh",
            "Indore",
            "Bhopal",
            "Patna",
            "Noida",
            "Gurugram",
            "Kochi",
            "Bhubaneswar",
            "Surat",
            "Nagpur"
        ]
    )

    employment_type = st.selectbox(
        "Employment Type",
        [
            "Full-Time",
            "Part-Time",
            "Contract"
        ]
    )

st.divider()
# -------------------------------
# Prediction Button
# -------------------------------

if st.button("💰 Predict Salary", use_container_width=True):

    # Create Input DataFrame
    input_df = pd.DataFrame({

        "Age": [age],

        "Gender": [gender],

        "Education_Level": [education],

        "Years_of_Experience": [experience],

        "Job_Title": [job_title],

        "Department": [department],

        "City": [city],

        "Employment_Type": [employment_type],

        "Performance_Rating": [performance]

    })

    try:

        # Encode & Arrange Features
        processed_input = prepare_input(
            input_df,
            label_encoders,
            feature_columns
        )

        # Predict Salary
        predicted_salary = predict_salary(
            model,
            processed_input
        )

        # Store Prediction
        st.session_state["salary"] = predicted_salary

    except Exception as e:

        st.error(f"Prediction Error: {e}")
        # -------------------------------
# Display Prediction Result
# -------------------------------

if "salary" in st.session_state:

    st.success("✅ Salary Prediction Completed Successfully!")

    salary = st.session_state["salary"]

    # Indian Currency Format
    formatted_salary = f"₹ {salary:,.0f}"

    st.markdown(
        f"""
        <div class="result-box">
            💰 Estimated Annual Salary <br><br>
            {formatted_salary}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.balloons()
    st.divider()

st.subheader("ℹ️ About")

st.write("""
This project is an end-to-end Machine Learning solution developed
to predict employee salaries. It includes data analysis, feature
engineering, model development, performance evaluation, and a
user-friendly web application for real-time salary prediction.
""")
