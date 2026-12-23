import torch

# one weight, one example: prediction = w * x, loss = (prediction - y)^2
x, y, lr = 3.0, 12.0, 0.05
w = torch.tensor(1.0, requires_grad=True)
optimizer = torch.optim.SGD([w], lr=lr)

for step in range(1, 4):
    optimizer.zero_grad()
    loss = (w * x - y) ** 2
    loss.backward()
    by_hand = 2 * (w.item() * x - y) * x
    print(f"step {step}: w={w.item():.2f} loss={loss.item():.2f} grad={w.grad.item():.2f} by hand={by_hand:.2f}")
    optimizer.step()
print(f"after 3 steps: w={w.item():.2f} (the answer is {y / x:.0f})")
