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

