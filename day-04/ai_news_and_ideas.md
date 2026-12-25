# Day 04 — Ideas I found interesting

## December's open-weight wave: big models anyone can download

This month brought a wave of new open-weight models — models whose
trained weights anyone can download and run. Reading a roundup of the
December releases, I noticed a pattern: many use mixture of experts,
so the total size is huge but only a small part is active per word.
Alibaba's Qwen4-35B-A3B, for example, has about 56 billion parameters
in total but only around 3 to 3.8 billion active, is Apache 2.0
licensed, handles text, image and video, and can run on local
hardware. Amazon's Ergo and DeepSeek's V4.1-Flash are much bigger and
need servers, while Nvidia's Nemotron 3.5 Decision is small and made
for choosing between options inside agents.

The lesson I took: "open" does not always mean "runs on my laptop",
and the licence matters as much as the size. Here is a tiny helper I
wrote to estimate whether a model could fit in memory, using the
active parameters and 4-bit quantization (about 0.5 bytes per weight):

```python
# Estimate memory for a model at 4-bit quantization.
# 4 bits = 0.5 bytes per parameter, plus some room for overhead.
def estimate_gb(active_params_billions, bytes_per_param=0.5):
    return active_params_billions * bytes_per_param * 1.2  # +20% overhead

models = {
    "Qwen4-35B-A3B (active part)": 3.8,
    "Nemotron 3.5 Decision": 8.49,
    "Amazon Ergo (active part)": 55,
}
for name, active in models.items():
    print(name, "-> about", round(estimate_gb(active), 1), "GB at 4-bit")
```

Source: https://blog.lightchain.ai/blog-details/new-open-weight-models-december-2026
