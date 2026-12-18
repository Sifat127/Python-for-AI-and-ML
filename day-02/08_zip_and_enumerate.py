"""
Question 8: How do zip() and enumerate() help with datasets?
Answer: zip() pairs features with labels; enumerate() gives an
index while looping, useful for progress messages.
"""
features = [2, 5, 1, 6]          # study hours
labels = [0, 1, 0, 1]            # fail / pass
# Pair each feature with its label
dataset = list(zip(features, labels))
print("Dataset (hours, label):", dataset)
# Loop with an index
for index, (hours, label) in enumerate(dataset, start=1):
    print(f"Sample {index}: {hours} hours -> label {label}")
