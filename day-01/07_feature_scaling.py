"""
Question 7: Scale features to the 0-1 range (min-max scaling).
Answer: (value - min) / (max - min) for every value.
"""
features = [10, 20, 30, 40, 50]
low, high = min(features), max(features)
scaled = [(x - low) / (high - low) for x in features]
print("Original:", features)
print("Scaled:", scaled)
