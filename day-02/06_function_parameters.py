"""
Question 6: How do default and keyword arguments help ML code?
Answer: Defaults give sensible model settings, and keyword
arguments let us change only the settings we care about.
"""
def train_model(epochs=10, learning_rate=0.01, verbose=True):
    """Pretend to train a model with the given settings."""
    if verbose:
        print(f"Training for {epochs} epochs, lr={learning_rate}")
    return {"epochs": epochs, "learning_rate": learning_rate}

# Use all defaults
print(train_model())
# Change only one setting by name
print(train_model(epochs=50))
# Change several settings
print(train_model(epochs=100, learning_rate=0.001, verbose=False))
