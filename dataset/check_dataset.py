import pandas as pd

data = pd.read_csv(
    "dataset/diabetes_risk_prediction_dataset.csv"
)

print("Dataset loaded successfully!")

print("\nDataset Shape:")
print(data.shape)

print("\nColumn Names:")
print(data.columns.tolist())

print("\nFirst 5 Rows:")
print(data.head())


# Step 2: Dataset Information

print("\nDataset Information:")
data.info()

# Step 3: Check Missing Values

print("\nMissing Values:")
print(data.isnull().sum())

# Step 4: Check Duplicate Values

print("\nDuplicate Rows:")
print(data.duplicated().sum())

# Step 5: Check Diabetes Risk Categories

print("\nDiabetes Risk Distribution:")
print(data["Diabetes_Risk"].value_counts())

# Step 6: Statistical Information

print("\nStatistical Information:")
print(data.describe())
