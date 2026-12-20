# Day 03 — Ideas I found interesting

## Small AI models that run on the phone itself

Today I read about small language models — models with roughly 1 to 8
billion parameters that run directly on a laptop or phone instead of in a
big data centre. With 4-bit quantization, a 3B model needs around 2 GB of
memory, so tasks like summarising, classifying and simple chat can happen
offline, fast, and privately, because the data never leaves the device.

This idea excites me because it means AI apps do not always need the
cloud. A student app, for example, could answer simple questions offline.

Here is a tiny routing idea I tried: use a small on-device model for easy
questions and only call a bigger model when the question looks hard.

```python
# A simple router: easy questions stay on the device,
# hard questions go to a bigger model
def choose_model(question):
    hard_words = ["explain", "prove", "compare", "why"]
    if any(word in question.lower() for word in hard_words):
        return "big cloud model"
    return "small on-device model"

print(choose_model("What is 2 + 2?"))            # small on-device model
print(choose_model("Explain why the sky is blue"))  # big cloud model
```

Source: https://devstudioonline.com/articles/ai/small-language-models-and-on-device-ai-when-smaller-is-better/
