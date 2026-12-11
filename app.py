from flask import Flask, render_template, request
import pandas as pd
import pickle

# Create Flask application
app = Flask(__name__)

# Load trained ML model
with open("diabetes_model.pkl", "rb") as file:
    model = pickle.load(file)


# Numeric features
NUMERIC_FEATURES = [
    "Age", "Height_cm", "Weight_kg", "BMI",
    "Waist_Circumference_cm", "Blood_Glucose",
    "HbA1c", "Fasting_Blood_Sugar", "Insulin_Level",
    "Blood_Pressure_Systolic", "Blood_Pressure_Diastolic",
    "Total_Cholesterol", "HDL", "LDL", "Triglycerides",
    "Heart_Rate", "Exercise_Hours_Per_Week",
    "Daily_Walking_Minutes", "Sleep_Hours",
    "Daily_Water_Intake_L"
]


# All model input features
FEATURES = [
    "Age", "Gender", "Country", "Height_cm", "Weight_kg",
    "BMI", "Waist_Circumference_cm", "Blood_Glucose",
    "HbA1c", "Fasting_Blood_Sugar", "Insulin_Level",
    "Blood_Pressure_Systolic", "Blood_Pressure_Diastolic",
    "Total_Cholesterol", "HDL", "LDL", "Triglycerides",
    "Heart_Rate", "Physical_Activity_Level",
    "Exercise_Hours_Per_Week", "Daily_Walking_Minutes",
    "Diet_Quality", "Sugar_Intake_Level", "Sleep_Hours",
    "Stress_Level", "Smoking_Status", "Alcohol_Consumption",
    "Family_History_Diabetes", "Hypertension", "Heart_Disease",
    "Fatty_Liver", "PCOS", "Medication_Adherence",
    "Work_Type", "Residence_Type", "Daily_Water_Intake_L"
]


# HOME PAGE
@app.route("/")
def home():
    return render_template("home.html")


# INPUT PAGE
@app.route("/start")
def start():
    return render_template(
        "index.html",
        features=FEATURES,
        numeric_features=NUMERIC_FEATURES
    )


# DIABETES RISK PREDICTION

# DIABETES RISK PREDICTION
@app.route("/predict", methods=["POST"])
def predict():

    try:
        values = {}

        for feature in FEATURES:

            value = request.form.get(feature, "").strip()

            if not value:
                return render_template(
                    "index.html",
                    features=FEATURES,
                    numeric_features=NUMERIC_FEATURES,
                    error="Please fill in all fields."
                )

            if feature in NUMERIC_FEATURES:
                values[feature] = float(value)
            else:
                values[feature] = value

        # Convert input into DataFrame
        input_data = pd.DataFrame([values])

        # Predict diabetes risk
        result = model.predict(input_data)[0]

        print("PREDICTION RESULT:", result)

        return render_template(
            "index.html",
            features=FEATURES,
            numeric_features=NUMERIC_FEATURES,
            prediction=str(result)
        )

    except Exception as e:

        print("ERROR:", e)

        return render_template(
            "index.html",
            features=FEATURES,
            numeric_features=NUMERIC_FEATURES,
            error=str(e)
        )


# STATISTICAL ANALYSIS
@app.route("/analysis")
def analysis():

    try:
        data = pd.read_csv(
            "dataset/diabetes_risk_prediction_dataset.csv"
        )

        # Dataset information
        total_records = data.shape[0]
        total_columns = data.shape[1]

        # Statistical summary
        statistical_summary = data.describe().round(2)

        # Average health values
        columns = [
            "Age",
            "BMI",
            "Blood_Glucose",
            "HbA1c",
            "Blood_Pressure_Systolic"
        ]

        average_values = data[columns].mean().round(2)

        # Missing values
        missing_values = data.isnull().sum()

        # Risk category count
        risk_count = data["Diabetes_Risk"].value_counts()

        # Risk category percentage
        risk_percentage = (
            data["Diabetes_Risk"]
            .value_counts(normalize=True) * 100
        ).round(2)

        # Correlation analysis
        correlation = data[columns].corr().round(2)

        return render_template(
            "analysis.html",
            total_records=total_records,
            total_columns=total_columns,
            statistical_summary=statistical_summary.to_html(
                classes="table", border=0
            ),
            average_values=average_values.to_dict(),
            missing_values=missing_values.to_dict(),
            risk_count=risk_count.to_dict(),
            risk_percentage=risk_percentage.to_dict(),
            correlation=correlation.to_html(
                classes="table", border=0
            )
        )

    except Exception as e:
        print("ANALYSIS ERROR:", e)
        return f"Statistical Analysis Error: {str(e)}"


# RUN FLASK APPLICATION
if __name__ == "__main__":
    app.run(debug=True)
"python"