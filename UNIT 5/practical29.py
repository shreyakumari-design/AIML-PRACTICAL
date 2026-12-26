# Practical 29: Confusion matrix accuracy
tp = int(input("True Positive (TP): "))
tn = int(input("True Negative (TN): "))
fp = int(input("False Positive (FP): "))
fn = int(input("False Negative (FN): "))
total = tp + tn + fp + fn
accuracy = (tp+tn)/total if total else 0
print(f"Accuracy = {accuracy*100:.2f}%")