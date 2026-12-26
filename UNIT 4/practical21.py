# Practical 21: Confidence factors
rules = [
    ("fever", "possible_flu", 0.6),
    ("cough", "possible_flu", 0.5),
    ("body_pain", "possible_flu", 0.4)
]
observed = {"fever", "cough"}
confidence = 1.0
for symptom, conclusion, weight in rules:
    if symptom in observed:
        confidence *= (1-weight)
confidence = 1-confidence
print("Observed symptoms:", observed)
print(f"Combined confidence of possible flu: {confidence:.2f}")
