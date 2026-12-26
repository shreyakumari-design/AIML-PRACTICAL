# Practical 28: Demonstrate model complexity / bias-variance idea
# Compare training and test errors for illustrative model complexities.
models = ["Simple", "Medium", "Complex"]
training_error = [0.30, 0.12, 0.02]
test_error = [0.32, 0.15, 0.25]
for name, tr, te in zip(models, training_error, test_error):
    print(f"{name:8} Training error={tr:.2f}, Test error={te:.2f}")
print("A very simple model may underfit; a very complex model may overfit.")
