"""
Question 5: How does training know when to stop?
Answer: It repeats updates while the error is above a target,
and stops when the error is small enough (convergence).
"""
error = 1.0          # starting error
target = 0.01        # stop when error drops below this
epoch = 0
# Each epoch, the model improves and error shrinks by 30%
while error > target and epoch < 100:
    error *= 0.7
    epoch += 1
    print(f"Epoch {epoch}: error = {error:.4f}")
print("Training stopped after", epoch, "epochs")
