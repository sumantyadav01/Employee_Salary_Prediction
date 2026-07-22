# Employee Salary Prediction Using Machine Learning

## Project Overview

This project predicts an employee's annual salary using Machine Learning. The prediction is based on employee details such as age, gender, education level, years of experience, job title, department, city, employment type, and performance rating.

The project includes data preprocessing, exploratory data analysis (EDA), model building, model evaluation, and a Streamlit web application for salary prediction.

---

## Dataset Information

**Dataset Name:** employee_salary_dataset_1000.csv

**Cleaned Dataset:** cleaned_employee_salary_dataset.csv

**Total Records:** 1000

**Target Variable:** Salary

### Features

- Employee_ID
- Age
- Gender
- Education_Level
- Years_of_Experience
- Job_Title
- Department
- City
- Employment_Type
- Performance_Rating
- Salary

---

## Project Files

### Jupyter Notebooks

- 01_Data_Loading.ipynb
- 02_Data_Cleaning.ipynb
- 03_Exploratory_Data_Analysis.ipynb
- 04_Feature_Engineering.ipynb
- 05_Model_Building.ipynb
- 06_Model_Evaluation.ipynb

### Model Files

- salary_model.pkl
- label_encoders.pkl
- feature_columns.pkl

### Dataset Files

- employee_salary_dataset_1000.csv
- cleaned_employee_salary_dataset.csv

### Train-Test Files

- X_train.csv
- X_test.csv
- y_train.csv
- y_test.csv

### Prediction File

- prediction_results.csv

### Streamlit Application

- App/app.py
- App/utils.py
- App/style.css

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit

---

## Machine Learning Workflow

1. Data Loading
2. Data Cleaning
3. Exploratory Data Analysis (EDA)
4. Feature Engineering
5. Model Building
6. Model Evaluation
7. Model Saving
8. Streamlit Web Application

---

## Installation Requirements

Install all required libraries:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn streamlit joblib openpyxl
```

---

## Steps to Run the Project

### Step 1

Download or clone the project.

### Step 2

Open the project folder in VS Code.

### Step 3

Open Terminal.

### Step 4

Run the Streamlit application.

```bash
streamlit run App/app.py
```

### Step 5

Enter employee details.

### Step 6

Click on **Predict Salary**.

The application will display the predicted annual salary.

---

## Future Scope

- Improve prediction accuracy using advanced Machine Learning algorithms.
- Add more employee features.
- Connect the application with a database.
- Deploy the project on cloud platforms.

---

## Author

**Name:** Sumant Kumar

**Project:** Employee Salary Prediction Using Machine Learning
