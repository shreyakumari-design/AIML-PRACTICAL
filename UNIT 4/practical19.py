# Practical 19: Bayes theorem diagnostic example
p_disease = 0.01
p_positive_given_disease = 0.90
p_positive_given_no_disease = 0.05
p_positive = (p_positive_given_disease * p_disease +
              p_positive_given_no_disease * (1-p_disease))
posterior = p_positive_given_disease * p_disease / p_positive
print(f"P(positive) = {p_positive:.4f}")
print(f"P(disease | positive) = {posterior:.4f} ({posterior*100:.2f}%)")
