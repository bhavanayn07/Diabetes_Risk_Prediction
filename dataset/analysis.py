import pandas as pd

# Load dataset
data = pd.read_csv(
    "dataset/diabetes_risk_prediction_dataset.csv"
)

print("\n===== DATASET INFORMATION =====")

print("Total Records:", data.shape[0])
print("Total Columns:", data.shape[1])

# Statistical summary
print("\n===== STATISTICAL SUMMARY =====")

print(data.describe())

# Average health measurements
print("\n===== AVERAGE HEALTH VALUES =====")

columns = [
    "Age",
    "BMI",
    "Blood_Glucose",
    "HbA1c",
    "Blood_Pressure_Systolic"
]

print(data[columns].mean())

# Missing values
print("\n===== MISSING VALUES =====")

print(data.isnull().sum())

# Diabetes risk category count
print("\n===== RISK CATEGORY COUNT =====")

risk_count = data["Diabetes_Risk"].value_counts()

print(risk_count)

# Risk category percentage
print("\n===== RISK CATEGORY PERCENTAGE =====")

risk_percentage = (
    data["Diabetes_Risk"]
    .value_counts(normalize=True) * 100
)

print(risk_percentage.round(2))

# Correlation analysis
print("\n===== CORRELATION ANALYSIS =====")

print(data[columns].corr().round(2))

print("\nStatistical Analysis Completed!")

