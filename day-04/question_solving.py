"""
Day 04 - Question solving

Today I practised Python ideas that quietly power a lot of AI code:
recursion, decorators, regular expressions, JSON and random seeds.
Each question below is one small idea with its solution.
"""

# ---------------------------------------------------------------------
# Question 1: What is recursion, and why does AI code use it?
# Answer: Recursion is when a function calls itself on a smaller piece
# of the problem. Decision trees, folder searches and nested JSON data
# are all tree-shaped, so recursion fits them naturally.
# ---------------------------------------------------------------------

def count_leaves(tree):
    """Count the leaf values in a nested list, however deep it goes."""
    if not isinstance(tree, list):    # base case: a single value
        return 1
    # Recursive case: add up the leaves of every smaller branch
    return sum(count_leaves(branch) for branch in tree)

# Imagine a tiny decision tree stored as nested lists
decision_tree = [["rain", "stay home"], ["sunny", ["park", "beach"]]]
print("Leaf values in the tree:", count_leaves(decision_tree))

def factorial(n):
    """Classic recursion: n! = n * (n-1)!, with 0! = 1 as the base case."""
    if n == 0:
        return 1
    return n * factorial(n - 1)

print("5! =", factorial(5))
# My feeling: recursion felt confusing at first, but thinking in terms
# of "base case + smaller problem" made it click for me.

# ---------------------------------------------------------------------
# Question 2: What is a decorator, and how can it time my training?
# Answer: A decorator wraps a function with extra behaviour without
# changing the function itself. Timing, logging and retrying are
# perfect jobs for decorators in ML experiments.
# ---------------------------------------------------------------------

import time
from functools import wraps

def timer(func):
    """Print how long the wrapped function takes to run."""
    @wraps(func)                       # keep the original name/docs
    def wrapper(*args, **kwargs):
        start = time.perf_counter()    # high-resolution clock
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f} seconds")
        return result
    return wrapper

@timer                                 # this line applies the decorator
def train_dummy_model(epochs):
    """Pretend to train: just loop and accumulate a fake loss."""
    loss = 1.0
    for _ in range(epochs):
        loss *= 0.99                   # loss slowly goes down
    return loss

final_loss = train_dummy_model(1000)
print("Final loss:", round(final_loss, 6))

# ---------------------------------------------------------------------
# Question 3: How do regular expressions clean messy text data?
# Answer: The re module finds patterns in text. Before training a
# model on reviews or messages, we often pull out numbers, remove
# links, or mask emails and phone numbers for privacy.
# ---------------------------------------------------------------------

import re

review = "Contact me at sifat@example.com or 01712345678, price was 450 taka!"

# Find all email addresses with a simple pattern
emails = re.findall(r"[\w.]+@[\w.]+\.\w+", review)
print("Emails found:", emails)

# Mask phone numbers (11 digits starting with 01) before sharing data
masked = re.sub(r"01\d{9}", "[PHONE]", review)
masked = re.sub(r"[\w.]+@[\w.]+\.\w+", "[EMAIL]", masked)
print("Masked text:", masked)

# Pull every number out of the text as a feature
numbers = re.findall(r"\d+", review)
print("Numbers in text:", numbers)

# ---------------------------------------------------------------------
# Question 4: Why is JSON everywhere in AI, and how do I use it?
# Answer: APIs, model configs and datasets often speak JSON. Python's
# json module converts between JSON text and dictionaries, so I can
# save my experiment settings and load them back exactly.
# ---------------------------------------------------------------------

import json

# A small experiment config, like the ones real ML projects keep
config = {
    "model": "knn",
    "k": 3,
    "features": ["age", "income", "score"],
    "train_ratio": 0.8,
}

# dumps() turns the dictionary into JSON text (indent = pretty print)
config_text = json.dumps(config, indent=2)
print("Config as JSON:")
print(config_text)

# loads() parses JSON text back into a Python dictionary
loaded = json.loads(config_text)
print("Loaded model name:", loaded["model"], "| k =", loaded["k"])
print("Same as original?", loaded == config)

# ---------------------------------------------------------------------
# Question 5: Why do ML people set a random seed, and how do I split
# data into train and test sets by hand?
# Answer: Shuffling uses randomness. A fixed seed makes the shuffle
# repeatable, so my experiment gives the same result every run and
# I can honestly compare two models on the same split.
# ---------------------------------------------------------------------

import random

data = list(range(1, 21))              # pretend these are 20 samples

random.seed(42)                        # the famous seed: same shuffle always
shuffled = data[:]                     # copy first, keep the original safe
random.shuffle(shuffled)

split_point = int(len(shuffled) * 0.8)  # 80% train, 20% test
train_set = shuffled[:split_point]
test_set = shuffled[split_point:]

print("Train set:", train_set)
print("Test set:", test_set)
print("Sizes:", len(train_set), "train /", len(test_set), "test")
# Run this file twice: the split is identical, thanks to the seed.
