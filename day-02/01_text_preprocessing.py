"""
Question 1: How do we clean raw text before feeding it to an AI model?
Answer: Lowercase it, strip extra spaces and remove punctuation so
the same word is always represented in the same way.
"""
import string

raw_text = "  Hello, AI World! Learning Python is FUN.  "
# Step 1: normalise case and trim spaces
text = raw_text.strip().lower()
# Step 2: remove punctuation characters
for mark in string.punctuation:
    text = text.replace(mark, "")
# Step 3: split into tokens (words)
tokens = text.split()
print("Clean text:", text)
print("Tokens:", tokens)
print("Token count:", len(tokens))
