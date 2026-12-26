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

# ---------------------------------------------------------------------
# Question 3: How do I try every combination of hyperparameters?
# Answer: itertools.product gives me every combination of values from
# several lists. That is exactly a grid search: try each combination,
# keep the one with the best score.
# ---------------------------------------------------------------------

from itertools import product

# The settings I want to search over
learning_rates = [0.1, 0.01, 0.001]
max_depths = [2, 4, 6]

# A pretend scoring rule so this example runs anywhere:
# the best pair here is learning_rate 0.01 with depth 4.
def fake_score(learning_rate, max_depth):
    return 1.0 - abs(learning_rate - 0.01) * 2 - abs(max_depth - 4) * 0.05


best_pair = None
best_score = -1.0

# product() walks through all 3 x 3 = 9 combinations for me
for lr, depth in product(learning_rates, max_depths):
    score = fake_score(lr, depth)
    print(f"lr={lr:<6} depth={depth}  score={score:.3f}")
    if score > best_score:
        best_score = score
        best_pair = (lr, depth)

print("Best combination:", best_pair, "with score", round(best_score, 3))
# My feeling: grid search sounded advanced, but it is really just
# "try every combination and remember the best" - product does the loop.

# ---------------------------------------------------------------------
# Question 4: Why use logging instead of print in training code?
# Answer: print is fine for quick checks, but logging gives every
# message a level (INFO, WARNING, ERROR) and a time. When a long
# training run goes wrong at 2 AM, the log tells me where and when.
# ---------------------------------------------------------------------

import logging

# One setup line: show the time, the level and the message
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)s  %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("training")

# Normal progress goes to INFO
logger.info("Loading dataset: 1200 rows")
logger.info("Epoch 1 finished, loss = 0.693")

# Something odd but not fatal goes to WARNING
logger.warning("12 rows had missing values and were skipped")

# A real problem goes to ERROR, so it stands out in a long log
logger.error("Checkpoint folder is full - could not save the model")

# The nice part: later I can raise the level to WARNING and the INFO
# messages disappear without deleting a single line of code.
print("Logging demo done - compare the lines above with plain print.")
