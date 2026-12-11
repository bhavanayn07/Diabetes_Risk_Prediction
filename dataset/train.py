
import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# 1. Load dataset
data = pd.read_csv(
    "dataset/diabetes_risk_prediction_dataset.csv"
)

print("Dataset loaded successfully!")
print("Total Records:", data.shape[0])
print("Total Columns:", data.shape[1])

# 2. Remove duplicate records
data = data.drop_duplicates()

print("Records after removing duplicates:", len(data))

# 3. Separate X and Y

# X = Independent variables (input features)
X = data.drop(columns=[
    "Patient_ID",
    "Diabetes_Risk",
    "Diabetes_Risk_Score",
    "AI_Health_Recommendation",
    "Doctor_Consultation_Needed"
])

# Y = Dependent variable (target output)
y = data["Diabetes_Risk"]

print("\nX Shape:", X.shape)
print("Y Shape:", y.shape)

print("\nRisk Categories:")
print(y.value_counts())

# 4. Identify numerical and categorical columns
numerical_columns = X.select_dtypes(
    include=["number"]
).columns.tolist()

categorical_columns = X.select_dtypes(
    include=["object", "category", "bool"]
).columns.tolist()

# 5. Preprocessing numerical data
numerical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median"))
])

# 6. Preprocessing categorical data
categorical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# 7. Combine preprocessing
preprocessor = ColumnTransformer(transformers=[
    ("numeric", numerical_pipeline, numerical_columns),
    ("categorical", categorical_pipeline, categorical_columns)
])

# 8. Create Random Forest model
model = Pipeline(steps=[
    ("preprocessing", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    ))
])

# 9. Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Data:", X_train.shape)
print("Testing Data:", X_test.shape)

# 10. Train the model
model.fit(X_train, y_train)

print("\nModel Training Completed!")

# 11. Predict using testing data
y_pred = model.predict(X_test)

print("\nPrediction Completed!")

# 12. Compare actual and predicted values
comparison = pd.DataFrame({
    "Actual Risk": y_test.values,
    "Predicted Risk": y_pred
})

print("\nActual vs Predicted Results:")
print(comparison.head(20))

# 13. Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

# 14. Classification report
print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    zero_division=0
))

# 15. Confusion matrix
print("\nConfusion Matrix:")
print(confusion_matrix(
    y_test,
    y_pred,
    labels=["Low", "Moderate", "High"]
))

# 16. Save trained model
with open("diabetes_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("\nModel Saved Successfully!")
print("File Name: diabetes_model.pkl")

# 17. Save prediction comparison
comparison.to_csv(
    "prediction_results.csv",
    index=False
)

print("Prediction Results Saved Successfully!")
