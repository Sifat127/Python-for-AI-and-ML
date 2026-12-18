"""
Question 9: How do we handle bad data without crashing?
Answer: Wrap risky conversions in try/except and skip or fix
values that cannot be converted to numbers.
"""
raw_values = ["12.5", "bad", "7.0", "", "20"]
clean_values = []
for value in raw_values:
    try:
        clean_values.append(float(value))  # may raise ValueError
    except ValueError:
        print(f"Skipping invalid value: {value!r}")
print("Clean values:", clean_values)
print("Average:", sum(clean_values) / len(clean_values))
