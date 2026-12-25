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
