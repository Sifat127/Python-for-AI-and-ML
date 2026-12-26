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
