"""
Day 04 - Linear regression from scratch (least squares)

Yesterday I used gradient descent to fit a line step by step. Today I
learned the direct formula: least squares finds the best slope and
intercept in one calculation by minimising the squared errors.

Example: predict a student's exam score from hours studied.
"""

def linear_regression(x_values, y_values):
    """Return (slope, intercept) of the least-squares best-fit line.

    slope     = sum((x - mean_x) * (y - mean_y)) / sum((x - mean_x)^2)
    intercept = mean_y - slope * mean_x
    """
    n = len(x_values)
    mean_x = sum(x_values) / n
    mean_y = sum(y_values) / n

    numerator = sum((x - mean_x) * (y - mean_y)
                    for x, y in zip(x_values, y_values))
    denominator = sum((x - mean_x) ** 2 for x in x_values)
    slope = numerator / denominator
    intercept = mean_y - slope * mean_x
    return slope, intercept


def mean_squared_error(x_values, y_values, slope, intercept):
    """Average squared gap between predictions and real values."""
    errors = [(y - (slope * x + intercept)) ** 2
              for x, y in zip(x_values, y_values)]
    return sum(errors) / len(errors)


if __name__ == "__main__":
    hours_studied = [1, 2, 3, 4, 5, 6, 7, 8]
    exam_scores = [35, 42, 50, 55, 63, 70, 74, 82]

    slope, intercept = linear_regression(hours_studied, exam_scores)
    print(f"Best-fit line: score = {slope:.2f} * hours + {intercept:.2f}")
    print("Each extra hour adds about", round(slope, 1), "marks.")
    print("Mean squared error:",
          round(mean_squared_error(hours_studied, exam_scores, slope, intercept), 2))

    # Predict for a new student who studied 10 hours
    print("Predicted score for 10 hours:", round(slope * 10 + intercept, 1))

    # My feeling: gradient descent and least squares reach the same
    # line; one walks there, the other jumps straight to it.
