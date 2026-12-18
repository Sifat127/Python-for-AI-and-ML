"""
Question 5: Simulate training epochs where loss decreases.
Answer: A loop repeats the update; here loss is multiplied by 0.8
each epoch to imitate learning.
"""
loss = 1.0
for epoch in range(1, 11):
    loss *= 0.8
    print(f"Epoch {epoch}: loss = {loss:.4f}")
