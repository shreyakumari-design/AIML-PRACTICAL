# Practical 26: Min-Max scaling and standardization
data = [10, 20, 30, 40, 50]
minimum, maximum = min(data), max(data)
mean = sum(data)/len(data)
variance = sum((x-mean)**2 for x in data)/len(data)
std = variance**0.5
minmax = [(x-minimum)/(maximum-minimum) for x in data]
standard = [(x-mean)/std for x in data]
print("Original:", data)
print("Min-Max scaled:", minmax)
print("Standardized:", standard)
