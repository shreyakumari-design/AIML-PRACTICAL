# Practical 30: Loan approval classification and metrics
actual = ["yes","no","yes","no","yes","no","yes","no"]
predicted = ["yes","no","no","no","yes","yes","yes","no"]
tp = sum(a=="yes" and p=="yes" for a,p in zip(actual,predicted))
tn = sum(a=="no" and p=="no" for a,p in zip(actual,predicted))
fp = sum(a=="no" and p=="yes" for a,p in zip(actual,predicted))
fn = sum(a=="yes" and p=="no" for a,p in zip(actual,predicted))
precision = tp/(tp+fp) if tp+fp else 0
recall = tp/(tp+fn) if tp+fn else 0
f1 = 2*precision*recall/(precision+recall) if precision+recall else 0
print("TP, TN, FP, FN:", tp, tn, fp, fn)
print(f"Precision={precision:.2f}, Recall={recall:.2f}, F1-score={f1:.2f}")