"""
Question 4: How does a decision tree make a prediction?
Answer: It follows if/elif rules on feature values until it
reaches a leaf that gives the final class.
"""
def predict_grade(study_hours, attendance):
    """Simple rule-based model, like a tiny decision tree."""
    if study_hours >= 5 and attendance >= 80:
        return "A"
    elif study_hours >= 3 and attendance >= 60:
        return "B"
    elif study_hours >= 1:
        return "C"
    else:
        return "F"

students = [(6, 90), (4, 70), (2, 50), (0, 40)]
for hours, attendance in students:
    print(hours, "hours,", attendance, "% attendance ->",
          predict_grade(hours, attendance))
