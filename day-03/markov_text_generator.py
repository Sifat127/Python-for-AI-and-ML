"""
A tiny Markov chain text generator.

Before big language models, this was a classic way to generate text:
learn which word usually follows each word, then keep picking the next
word at random from those choices. It is not smart, but it shows the
core idea behind language models - predicting the next word.
"""

import random
from collections import defaultdict

# A small training text for the generator to learn from
text = ("learning python is fun and learning ai is fun "
        "python helps me build ai and ai helps me learn faster")

# Build the chain: each word -> list of words that followed it
chain = defaultdict(list)
words = text.split()
for current_word, next_word in zip(words, words[1:]):
    chain[current_word].append(next_word)

print("What can follow 'learning'?", chain["learning"])
print("What can follow 'ai'?", chain["ai"])

# Generate a new sentence by walking the chain word by word
random.seed(7)                      # fixed seed, so the output is stable
current = "learning"
generated = [current]
for _ in range(9):
    choices = chain.get(current, [])
    if not choices:                 # dead end: no word ever followed this
        break
    current = random.choice(choices)
    generated.append(current)

print("Generated text:", " ".join(generated))
