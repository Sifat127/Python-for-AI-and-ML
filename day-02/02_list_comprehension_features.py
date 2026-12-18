"""
Question 2: How can list comprehensions create features quickly?
Answer: A comprehension builds a new list in one readable line,
e.g. squaring marks or keeping only passing scores.
"""
marks = [45, 78, 92, 33, 67, 88]
# Feature 1: squared marks (useful in some ML models)
squared = [m ** 2 for m in marks]
# Feature 2: pass/fail labels (1 = pass, 0 = fail)
labels = [1 if m >= 50 else 0 for m in marks]
# Feature 3: only the passing marks
passing = [m for m in marks if m >= 50]
print("Marks:", marks)
print("Squared:", squared)
print("Labels:", labels)
print("Passing only:", passing)
