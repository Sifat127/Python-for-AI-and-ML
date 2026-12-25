"""
Day 04 - K-means clustering from scratch

K-means groups similar points together without any labels. The loop
is simple and beautiful:
  1. Start with k centre points (centroids).
  2. Assign every point to its nearest centroid.
  3. Move each centroid to the average of its points.
  4. Repeat until the centroids stop moving.

It is used for customer segments, image colour compression and
finding patterns in data we do not understand yet.
"""

import math
import random


def distance(point_a, point_b):
    """Euclidean distance between two 2D points."""
    return math.sqrt((point_a[0] - point_b[0]) ** 2
                     + (point_a[1] - point_b[1]) ** 2)


def kmeans(points, k, max_iterations=100, seed=42):
    """Cluster points into k groups. Returns (centroids, assignments)."""
    random.seed(seed)                      # repeatable starting centres
    centroids = random.sample(points, k)   # pick k points as first centres

    for _ in range(max_iterations):
        # Step 1: assign each point to the nearest centroid
        assignments = []
        for point in points:
            nearest = min(range(k), key=lambda i: distance(point, centroids[i]))
            assignments.append(nearest)

        # Step 2: move each centroid to the mean of its points
        new_centroids = []
        for cluster in range(k):
            members = [p for p, a in zip(points, assignments) if a == cluster]
            if members:
                mean_x = sum(p[0] for p in members) / len(members)
                mean_y = sum(p[1] for p in members) / len(members)
                new_centroids.append((mean_x, mean_y))
            else:
                new_centroids.append(centroids[cluster])  # keep old centre

        # Step 3: stop when the centroids no longer move
        if new_centroids == centroids:
            break
        centroids = new_centroids

    return centroids, assignments


if __name__ == "__main__":
    # Two obvious groups: points near (1, 1) and points near (9, 9)
    points = [(1, 1), (1.5, 2), (2, 1), (1, 2.5),
              (9, 9), (8.5, 9.5), (9.5, 8), (8, 8.5)]

    centroids, assignments = kmeans(points, k=2)
    for point, cluster in zip(points, assignments):
        print(point, "-> cluster", cluster)
    print("Final centroids:", [(round(x, 2), round(y, 2)) for x, y in centroids])

    # My feeling: watching the centroids walk towards the group centres
    # made unsupervised learning feel much less mysterious.
