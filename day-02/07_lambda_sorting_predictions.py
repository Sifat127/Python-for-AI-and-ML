"""
Question 7: How do we rank model predictions by confidence?
Answer: Sort (label, confidence) pairs with a lambda key that
picks the confidence value, highest first.
"""
predictions = [("cat", 0.62), ("dog", 0.91), ("bird", 0.35),
               ("fish", 0.78)]
# lambda p: p[1] means "sort by the second item (confidence)"
ranked = sorted(predictions, key=lambda p: p[1], reverse=True)
for label, confidence in ranked:
    print(f"{label}: {confidence:.0%} confident")
print("Top prediction:", ranked[0][0])
