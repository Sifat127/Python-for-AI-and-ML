"""
Question 3: When do we use tuples and sets in AI data work?
Answer: Tuples store fixed records like (x, y) points; sets store
unique values like the distinct class labels in a dataset.
"""
# Each sample is a fixed (study_hours, sleep_hours) tuple
samples = [(4, 7), (2, 6), (5, 8), (4, 7)]
labels = ["pass", "fail", "pass", "pass"]
# Sets automatically remove duplicates
unique_samples = set(samples)
unique_labels = set(labels)
print("Samples:", samples)
print("Unique samples:", unique_samples)
print("Unique labels:", unique_labels)
print("Number of classes:", len(unique_labels))
