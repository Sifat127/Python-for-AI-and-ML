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

## Mixture of experts: only part of the model wakes up

Another idea I kept thinking about is **mixture of experts (MoE)**. A big
model is split into many smaller "expert" parts, and for each word only a
few experts are activated. Recent on-device models use this trick: a model
can have 35 billion parameters in total but only about 3 billion active at
a time, which is how it can run offline on a phone.

It reminds me of a study group: everyone knows something, but for each
question only the right two or three people speak.

```python
# Each expert is good at one topic; a router picks the best expert
experts = {
    "maths": lambda q: "Let me calculate that step by step.",
    "code": lambda q: "Let me write that function for you.",
    "story": lambda q: "Once upon a time...",
}

def route(question):
    if any(w in question for w in ["+", "sum", "multiply"]):
        return experts["maths"](question)
    if any(w in question for w in ["function", "code", "bug"]):
        return experts["code"](question)
    return experts["story"](question)

print(route("What is the sum of 5 and 7?"))
print(route("Write a function to sort a list"))
print(route("Tell me a tale about a robot"))
```

Source: https://crawpress.com/articles/daily-x-ai-brief-december-12-2026

## My feeling today

Day 03 made the picture clearer: Python basics like dictionaries,
generators and classes are not separate from AI — they are the building
blocks inside real models. And seeing big models shrink to fit a phone
makes me feel this field is moving towards everyone, including students
like me.
