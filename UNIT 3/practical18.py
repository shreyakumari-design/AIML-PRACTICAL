# Practical 18: Rule-based car fault diagnosis
battery = input("Does the engine crank? (yes/no): ").lower()
lights = input("Are headlights dim? (yes/no): ").lower()
fuel = input("Is fuel available? (yes/no): ").lower()
if battery == "no" and lights == "yes":
    diagnosis = "Possible weak/dead battery"
elif battery == "yes" and fuel == "no":
    diagnosis = "Fuel may be empty"
elif battery == "yes" and fuel == "yes":
    diagnosis = "Check ignition or other engine systems"
else:
    diagnosis = "Check battery connections and starter"
print("Diagnosis:", diagnosis)
