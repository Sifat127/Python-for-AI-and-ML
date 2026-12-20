"""
Day 03 - Question solving

Today I practised a few Python ideas that keep showing up in AI work.
Each question below is one small idea with its solution.
"""

# ---------------------------------------------------------------------
# Question 1: How do we count how often each word appears in a text?
# Answer: Loop through the words and keep a dictionary of counts.
# Word frequency is one of the oldest features in text classification:
# a spam filter, for example, learns which words appear in spam mail.
# ---------------------------------------------------------------------

text = "ai is fun and ai is powerful and python makes ai easy"
word_counts = {}                      # word -> how many times we saw it
for word in text.split():             # split() gives us the list of words
    # get(word, 0) returns the current count, or 0 for a new word
    word_counts[word] = word_counts.get(word, 0) + 1

print("Word counts:", word_counts)
# The most common word is a quick summary of the whole text
most_common = max(word_counts, key=word_counts.get)
print("Most common word:", most_common, word_counts[most_common], "times")

# ---------------------------------------------------------------------
# Question 2: How is a matrix stored in Python, and how do we transpose it?
# Answer: A matrix is a list of lists (rows). Transposing swaps rows and
# columns. Images, datasets and weight matrices are all matrices, so this
# small operation sits inside almost every ML model.
# ---------------------------------------------------------------------

matrix = [
    [1, 2, 3],      # row 1
    [4, 5, 6],      # row 2
]
# zip(*matrix) pairs up the first items of every row, then the second
# items, and so on - that is exactly the transpose
transposed = [list(row) for row in zip(*matrix)]

print("Original matrix:", matrix)
print("Transposed matrix:", transposed)
print("Shape changed from 2x3 to", len(transposed), "x", len(transposed[0]))

# ---------------------------------------------------------------------
# Question 3: How do generators help when a dataset is too big for memory?
# Answer: A generator yields one batch at a time instead of building the
# whole list. Training loops use this idea to feed data batch by batch.
# ---------------------------------------------------------------------

def batch_generator(data, batch_size):
    """Yield the data in small batches, one batch at a time."""
    for start in range(0, len(data), batch_size):
        # Slice out one batch; the rest stays untouched until asked for
        yield data[start:start + batch_size]

samples = list(range(1, 11))          # pretend these are 10 training samples
for batch_number, batch in enumerate(batch_generator(samples, 3), start=1):
    print(f"Batch {batch_number}: {batch}")

