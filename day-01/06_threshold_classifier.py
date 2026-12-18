"""
Question 6: Classify emails as spam or not spam by a score.
Answer: If the spam score crosses the threshold, label it spam.
"""
emails = [("Free money!!!", 0.95), ("Class tomorrow", 0.10), ("Win a prize", 0.82)]
for text, score in emails:
    label = "spam" if score >= 0.5 else "not spam"
    print(text, "->", label)
