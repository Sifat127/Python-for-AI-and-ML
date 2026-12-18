"""
Question 4: Write a function that predicts pass/fail from marks.
Answer: Compare the mark with a threshold inside the function.
"""
def predict(mark, threshold=40):
    return "pass" if mark >= threshold else "fail"

for mark in [35, 40, 72, 91]:
    print(mark, "->", predict(mark))
