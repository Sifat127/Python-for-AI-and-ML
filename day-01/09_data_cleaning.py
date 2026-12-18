"""
Question 9: Clean a dataset with missing and invalid values.
Answer: Keep only real numbers; replace None and skip text safely.
"""
raw = [10, None, "20", 30, "bad", 40]
clean = []
for value in raw:
    try:
        clean.append(float(value))
    except (TypeError, ValueError):
        print("Skipped invalid value:", value)
print("Clean data:", clean)
