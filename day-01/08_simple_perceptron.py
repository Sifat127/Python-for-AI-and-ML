"""
Question 8: Build a tiny perceptron (one artificial neuron).
Answer: Multiply inputs by weights, add bias, apply a step function.
"""
class Perceptron:
    def __init__(self, weights, bias):
        self.weights = weights
        self.bias = bias

    def predict(self, inputs):
        total = sum(w * x for w, x in zip(self.weights, inputs)) + self.bias
        return 1 if total >= 0 else 0

neuron = Perceptron(weights=[0.6, 0.4], bias=-0.5)
print("Input [1, 1] ->", neuron.predict([1, 1]))
print("Input [0, 0] ->", neuron.predict([0, 0]))
