
import pandas as pd

print("\n======================================")
print("     DIABETES RISK PREDICTION RESULT")
print("======================================")

# Patient details
age = int(input("Enter Age: "))
gender = input("Enter Gender: ")
bmi = float(input("Enter BMI: "))
glucose = float(input("Enter Blood Glucose: "))
hba1c = float(input("Enter HbA1c: "))

# Display patient details
print("\n========== PATIENT DETAILS ==========")

print("Age:", age)
print("Gender:", gender)
print("BMI:", bmi)
print("Blood Glucose:", glucose)
print("HbA1c:", hba1c)

# Simple educational risk category
if glucose >= 200 or hba1c >= 6.5:
    prediction = "High"
elif glucose >= 140 or hba1c >= 5.7:
    prediction = "Moderate"
else:
    prediction = "Low"

print("\n========== PREDICTION RESULT ==========")

print("Diabetes Risk Category:", prediction)

# Health suggestions
print("\n========== HEALTH SUGGESTIONS ==========")

if prediction == "High":
    print("1. Consult a qualified doctor.")
    print("2. Monitor blood glucose levels.")
    print("3. Follow a balanced diet.")
    print("4. Maintain regular physical activity.")

elif prediction == "Moderate":
    print("1. Reduce excess sugar intake.")
    print("2. Exercise regularly.")
    print("3. Maintain healthy body weight.")
    print("4. Monitor your health regularly.")

else:
    print("1. Continue a healthy lifestyle.")
    print("2. Eat nutritious food.")
    print("3. Exercise regularly.")
    print("4. Maintain healthy sleep habits.")

print("\n======================================")
print("Educational result only. Not a medical diagnosis.")
print("======================================")
