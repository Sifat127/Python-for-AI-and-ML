# Day 01 — Ideas I found interesting

Today I was reading about how modern AI apps understand meaning, not just
words. One idea stayed in my head: **embeddings**.

## What is an embedding?

An embedding turns a word or a sentence into a list of numbers. Words with
similar meaning get similar numbers, so a model can measure how close two
ideas are. This is the heart of search, recommendation and chatbots.

Here is a tiny example I tried with plain Python — no library, just the
idea:

```python
# Each word is a small list of numbers (its "meaning" in 3 dimensions)
embeddings = {
    "cat":   [0.9, 0.1, 0.2],
    "dog":   [0.8, 0.2, 0.3],
    "car":   [0.1, 0.9, 0.8],
    "truck": [0.2, 0.8, 0.9],
}

def distance(a, b):
    # Smaller distance = more similar meaning
    return sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5

print(distance(embeddings["cat"], embeddings["dog"]))    # small
print(distance(embeddings["cat"], embeddings["car"]))    # big
```

Cat and dog come out close, cat and car far apart — the numbers carry the
meaning. Real models learn these numbers from huge amounts of text, but the
idea is exactly this simple.

## My feeling today

Day 01 felt good. I started from data types and ended with a mini ML
pipeline and this embedding idea. Small steps, but the picture of how AI
works is slowly becoming clear to me.
