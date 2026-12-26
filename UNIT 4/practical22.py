# Practical 22: Weather prediction using probability weights
humidity = float(input("Enter humidity percentage: "))
temperature = float(input("Enter temperature in Celsius: "))
if humidity >= 80 and temperature < 25:
    weather = "Likely rainy"
elif humidity >= 70:
    weather = "Cloudy or possibly rainy"
elif temperature >= 32 and humidity < 50:
    weather = "Likely hot and dry"
else:
    weather = "Partly cloudy / moderate"
print("Predicted condition:", weather)