
print("================================")
print("DIABETES RISK PREDICTION RESULT")
print("================================")

age = int(input("Enter Age: "))
bmi = float(input("Enter BMI: "))
glucose = float(input("Enter Blood Glucose: "))
hba1c = float(input("Enter HbA1c: "))

print("\n========== PATIENT DETAILS ==========")
print("Age:", age)
print("BMI:", bmi)
print("Blood Glucose:", glucose)
print("HbA1c:", hba1c)

if glucose >= 200 or hba1c >= 6.5:
    prediction = "High"
elif glucose >= 140 or hba1c >= 5.7:
    prediction = "Moderate"
else:
    prediction = "Low"

print("\nDiabetes Risk Category:", prediction)

print("\nEducational result only.")
print("This is not a medical diagnosis.")
