# Practical 25: Naive Bayes classifier (without external libraries)
data = [("sunny","no"), ("sunny","no"), ("rainy","yes"),
        ("overcast","yes"), ("rainy","yes"), ("sunny","no")]
feature = input("Weather (sunny/rainy/overcast): ").lower()
classes = ["yes", "no"]
scores = {}
for c in classes:
    subset = [x for x in data if x[1] == c]
    prior = len(subset)/len(data)
    likelihood = (sum(1 for x in subset if x[0] == feature)+1)/(len(subset)+3)
    scores[c] = prior * likelihood
print("Class probabilities (unnormalized):", scores)
print("Predicted class:", max(scores, key=scores.get))