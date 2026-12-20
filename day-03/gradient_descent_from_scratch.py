"""
Gradient descent from scratch.

Almost every ML model learns the same way: measure the error, then take
a small step in the direction that reduces it. Here I fit the line
y = w * x to simple data and watch the weight w slowly find its best
value. Seeing the error fall epoch by epoch made training feel real.
"""

# Training data following y = 3 * x (the model has to discover w = 3)
data = [(1, 3), (2, 6), (3, 9), (4, 12)]

weight = 0.0            # start with a completely wrong weight
learning_rate = 0.01    # small steps, so we do not overshoot

for epoch in range(1, 101):
    total_error = 0
    gradient = 0
    for x, y in data:
        prediction = weight * x
        error = prediction - y
        total_error += error ** 2
        # The gradient tells us which way to move the weight:
        # if predictions are too high, the gradient pushes w down
        gradient += 2 * error * x
    # Average the gradient over all samples, then take one small step
    gradient /= len(data)
    weight -= learning_rate * gradient
    if epoch % 20 == 0:
        print(f"Epoch {epoch}: weight = {weight:.4f}, "
              f"error = {total_error / len(data):.4f}")

print("Final learned weight:", round(weight, 4), "(true value is 3)")
print("Prediction for x=10:", round(weight * 10, 2))
