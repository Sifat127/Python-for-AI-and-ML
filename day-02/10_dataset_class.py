"""
Question 10: Why use a class to represent a dataset?
Answer: A class bundles data with the methods that operate on
it, which is how real ML libraries organise datasets and models.
"""
class Dataset:
    """A tiny dataset holding features X and labels y."""

    def __init__(self, features, labels):
        self.features = features
        self.labels = labels

    def size(self):
        return len(self.features)

    def class_counts(self):
        counts = {}
        for label in self.labels:
            counts[label] = counts.get(label, 0) + 1
        return counts

    def summary(self):
        print(f"Samples: {self.size()}")
        print("Class counts:", self.class_counts())

data = Dataset([2, 5, 1, 6, 4], [0, 1, 0, 1, 1])
data.summary()
