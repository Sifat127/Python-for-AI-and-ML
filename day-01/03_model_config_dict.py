"""
Question 3: How can a dictionary store model settings?
Answer: Keys name each setting, values store the chosen option.
"""
config = {
    "model": "linear_regression",
    "learning_rate": 0.01,
    "epochs": 100,
    "batch_size": 32,
}
for key, value in config.items():
    print(key, "=", value)
