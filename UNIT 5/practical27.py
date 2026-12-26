# Practical 27: Student exam performance prediction
attendance = float(input("Attendance percentage: "))
internal = float(input("Internal marks out of 30: "))
if attendance >= 75 and internal >= 18:
    result = "Likely to PASS"
elif attendance >= 75 and internal >= 12:
    result = "Needs improvement"
else:
    result = "At risk of failing"
print("Prediction:", result)
