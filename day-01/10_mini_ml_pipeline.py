"""
Question 10: Build a mini ML pipeline: data -> train -> predict -> evaluate.
Answer: Learn a threshold from training data, predict test labels,
then measure accuracy.
"""
# 1. Data: (study_hours, passed)
train = [(1, 0), (2, 0), (4, 1), (5, 1), (6, 1), (3, 0)]
test = [(2, 0), (5, 1), (7, 1), (1, 0)]

# 2. Train: threshold = midpoint between class averages
fail_avg = sum(h for h, y in train if y == 0) / 3
pass_avg = sum(h for h, y in train if y == 1) / 3
threshold = (fail_avg + pass_avg) / 2
print("Learned threshold:", round(threshold, 2), "study hours")

# 3. Predict + 4. Evaluate
correct = 0
for hours, actual in test:
    predicted = 1 if hours >= threshold else 0
    correct += predicted == actual
    print(hours, "hours -> predicted", predicted, "| actual", actual)
print("Accuracy:", correct / len(test))
