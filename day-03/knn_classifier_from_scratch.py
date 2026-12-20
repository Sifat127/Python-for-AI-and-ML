"""
K-Nearest Neighbours (KNN) classifier from scratch.

Idea: to classify a new point, look at the K closest known points and
let them vote. There is no real "training" - the model just remembers
the data. I like KNN because the whole algorithm fits in a few lines,
yet it is used in recommendation and image search ideas.
"""

import math
from collections import Counter

# Each training sample: (study_hours, sleep_hours) -> label
training_data = [
    ((5, 7), "pass"),
    ((6, 8), "pass"),
    ((4, 6), "pass"),
    ((1, 5), "fail"),
    ((2, 4), "fail"),
    ((0, 6), "fail"),
]

def euclidean_distance(point_a, point_b):
    """Straight-line distance between two points."""
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(point_a, point_b)))

def predict(new_point, k=3):
    """Classify new_point by majority vote of its k nearest neighbours."""
    # Measure the distance to every known point
    distances = [
        (euclidean_distance(new_point, features), label)
        for features, label in training_data
    ]
    # Sort by distance and keep only the k closest neighbours
    distances.sort(key=lambda item: item[0])
    neighbours = distances[:k]
    # The most common label among the neighbours wins the vote
    votes = Counter(label for _, label in neighbours)
    return votes.most_common(1)[0][0], neighbours

new_student = (5, 6)   # studies 5 hours, sleeps 6 hours
prediction, neighbours = predict(new_student, k=3)
print("New student:", new_student)
print("Nearest neighbours:", neighbours)
print("Prediction:", prediction)
