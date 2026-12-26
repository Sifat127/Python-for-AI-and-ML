"""
Day 05 - Question solving

Today I practised Python tools that make my AI experiments cleaner:
pathlib, dataclasses, itertools, logging and statistics.
Each question below is one small idea with its solution.
"""

# ---------------------------------------------------------------------
# Question 1: How do I handle dataset file paths cleanly?
# Answer: pathlib treats paths as objects, not strings. I can join
# folders with the / operator, check if a file exists, and list every
# CSV in a dataset folder without worrying about slashes.
# ---------------------------------------------------------------------

from pathlib import Path

# A dataset folder built piece by piece - no manual slash joining
dataset_dir = Path("data") / "students"
train_file = dataset_dir / "train.csv"

print("Train file path:", train_file)
print("File name only:", train_file.name)
print("File extension:", train_file.suffix)
print("Parent folder:", train_file.parent)

# In a real project I check before reading, so the error is friendly
if train_file.exists():
    print("Ready to load", train_file)
else:
    print("Not found yet:", train_file, "- I will create the data first")

# Changing the extension is easy too: train.csv -> train_backup.json
print("Backup name idea:", train_file.with_suffix(".json"))

# My feeling: pathlib removed a whole class of silly path mistakes
# from my code. It reads like the folder structure I picture.

# ---------------------------------------------------------------------
# Question 2: What is a dataclass, and why use it for model settings?
# Answer: A dataclass is a class where Python writes the boring parts
# (__init__ and __repr__) for me. My experiment settings become one
# clear object with named fields and sensible defaults, instead of a
# loose dictionary where a typo fails silently.
# ---------------------------------------------------------------------

from dataclasses import dataclass, field


@dataclass
class ModelConfig:
    """Settings for one training run, with defaults I can override."""

    model_name: str = "decision_tree"
    max_depth: int = 4
    learning_rate: float = 0.01
    features: list = field(default_factory=list)  # safe mutable default


# Use all the defaults
config_a = ModelConfig(features=["study_hours", "sleep_hours"])
print("Config A:", config_a)

# Change only what this experiment needs
config_b = ModelConfig(model_name="logistic_regression", learning_rate=0.05)
print("Config B:", config_b)
print("Learning rate of B:", config_b.learning_rate)

# Two configs with the same values compare as equal - handy in tests
print("A equals a copy of A?", config_a == ModelConfig(
    features=["study_hours", "sleep_hours"]))
