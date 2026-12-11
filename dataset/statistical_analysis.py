
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load dataset
data = pd.read_csv(
    "dataset/diabetes_risk_prediction_dataset.csv"
)

print("DATASET LOADED SUCCESSFULLY!")

# 2. Dataset information
print("\n===== DATASET INFORMATION =====")

print("Total Records:", data.shape[0])
print("Total Columns:", data.shape[1])

print("\nColumn Names:")
print(data.columns.tolist())

# 3. Remove duplicate records
data = data.drop_duplicates()

print("\nRecords after removing duplicates:", len(data))

# 4. Missing value analysis
print("\n===== MISSING VALUE ANALYSIS =====")

print(data.isnull().sum())

# 5. Select numerical columns
numeric_data = data.select_dtypes(
    include=["number"]
)

# 6. Statistical summary
print("\n===== STATISTICAL SUMMARY =====")

print(numeric_data.describe().round(2))

# 7. Mean calculation
print("\n===== MEAN =====")

print(numeric_data.mean().round(2))

# 8. Median calculation
print("\n===== MEDIAN =====")

print(numeric_data.median().round(2))

# 9. Mode calculation
print("\n===== MODE =====")

print(numeric_data.mode().iloc[0])

# 10. Standard deviation
print("\n===== STANDARD DEVIATION =====")

print(numeric_data.std().round(2))

# 11. Minimum values
print("\n===== MINIMUM VALUES =====")

print(numeric_data.min())

# 12. Maximum values
print("\n===== MAXIMUM VALUES =====")

print(numeric_data.max())

# 13. Diabetes risk category count
print("\n===== DIABETES RISK COUNT =====")

risk_count = data["Diabetes_Risk"].value_counts()

print(risk_count)

# 14. Risk category percentage
print("\n===== DIABETES RISK PERCENTAGE =====")

risk_percentage = (
    data["Diabetes_Risk"]
    .value_counts(normalize=True) * 100
)

print(risk_percentage.round(2))

# 15. Correlation analysis
print("\n===== CORRELATION ANALYSIS =====")

selected_columns = [
    "Age",
    "BMI",
    "Blood_Glucose",
    "HbA1c",
    "Fasting_Blood_Sugar",
    "Blood_Pressure_Systolic"
]

correlation = data[selected_columns].corr()

print(correlation.round(2))

# 16. Risk category bar chart
plt.figure(figsize=(8, 5))

risk_count.plot(kind="bar")

plt.title("Diabetes Risk Category Distribution")
plt.xlabel("Diabetes Risk")
plt.ylabel("Number of Records")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("risk_category_analysis.png")
plt.show()

# 17. BMI histogram
plt.figure(figsize=(8, 5))

data["BMI"].hist(bins=20)

plt.title("BMI Distribution")
plt.xlabel("BMI")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("bmi_distribution.png")
plt.show()

# 18. Correlation heatmap
plt.figure(figsize=(9, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Health Factors Correlation")
plt.tight_layout()
plt.savefig("correlation_heatmap.png")
plt.show()

# 19. Save statistical summary
numeric_data.describe().to_csv(
    "statistical_summary.csv"
)

risk_percentage.to_csv(
    "risk_percentage.csv",
    header=["Percentage"]
)

print("\nSTATISTICAL ANALYSIS COMPLETED!")
print("Statistical files and graphs saved successfully!")
