"""
Day 04 - Naive Bayes spam filter from scratch

Naive Bayes is one of the oldest text classifiers, and it still works
surprisingly well for spam filtering. The idea: count how often each
word appears in spam and in normal mail, then use Bayes' rule to ask
"given these words, which class is more likely?"

It is called "naive" because it pretends every word is independent of
the others. That is not true, but the maths stays simple and fast.
"""

import math
from collections import Counter, defaultdict

# Small training set: (message, label). Real datasets have thousands.
training_data = [
    ("win money now free prize", "spam"),
    ("free offer claim your prize today", "spam"),
    ("cheap loans win cash now", "spam"),
    ("meeting tomorrow at ten in office", "ham"),
    ("please review the project report", "ham"),
    ("lunch with the team tomorrow", "ham"),
]


class NaiveBayesSpamFilter:
    """A tiny multinomial Naive Bayes classifier for text."""

    def __init__(self):
        self.class_counts = Counter()          # how many docs per class
        self.word_counts = defaultdict(Counter)  # class -> word -> count
        self.vocabulary = set()                # every word ever seen

    def train(self, data):
        for text, label in data:
            self.class_counts[label] += 1
            for word in text.split():
                self.word_counts[label][word] += 1
                self.vocabulary.add(word)

    def _log_probability(self, text, label):
        """Log of P(label) * P(words | label), with Laplace smoothing.

        We add logs instead of multiplying tiny probabilities, because
        multiplying many small numbers underflows to zero. Smoothing
        (+1) means a word never seen in a class does not kill the
        whole probability.
        """
        total_docs = sum(self.class_counts.values())
        log_prob = math.log(self.class_counts[label] / total_docs)
        total_words = sum(self.word_counts[label].values())
        vocab_size = len(self.vocabulary)
        for word in text.split():
            count = self.word_counts[label][word]  # 0 if unseen
            log_prob += math.log((count + 1) / (total_words + vocab_size))
        return log_prob

    def predict(self, text):
        """Return the label with the higher log probability."""
        scores = {label: self._log_probability(text, label)
                  for label in self.class_counts}
        return max(scores, key=scores.get)


if __name__ == "__main__":
    spam_filter = NaiveBayesSpamFilter()
    spam_filter.train(training_data)

    test_messages = [
        "free prize win now",                 # smells like spam
        "team meeting tomorrow morning",      # sounds like normal mail
        "claim cheap cash offer",             # spam again
    ]
    for message in test_messages:
        print(f"{message!r} -> {spam_filter.predict(message)}")

    # My feeling: six tiny examples already separate spam from ham.
    # Data quality and word counts do most of the work here.
