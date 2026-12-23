# module: the training loop and checkpoints
import torch
import torch.nn.functional as F

from data import CHARS, get_batch
from model import TinyGPT

BLOCK, BATCH = 32, 32


def loss_on(model, x, y):
    logits = model(x)  # (batch, tokens, vocabulary)
    return F.cross_entropy(logits.flatten(0, 1), y.flatten())


def new_run(seed=0):
    torch.manual_seed(seed)
    model = TinyGPT(len(CHARS), BLOCK)
    optimizer = torch.optim.AdamW(model.parameters(), lr=3e-3)
    generator = torch.Generator().manual_seed(seed)
    return model, optimizer, generator


def train(model, optimizer, generator, data, steps):
    model.train()
    for _ in range(steps):
        x, y = get_batch(data, BLOCK, BATCH, generator)
        optimizer.zero_grad()
        loss = loss_on(model, x, y)
        loss.backward()
        optimizer.step()


@torch.no_grad()
def evaluate(model, data, batches=20):
    model.eval()
    generator = torch.Generator().manual_seed(123)  # the same batches every time
    losses = [loss_on(model, *get_batch(data, BLOCK, BATCH, generator)).item() for _ in range(batches)]
    return sum(losses) / len(losses)


def save(path, model, optimizer, generator, step):
    torch.save(
        {"model": model.state_dict(), "optimizer": optimizer.state_dict(), "batches": generator.get_state(), "step": step},
        path,
    )


def load(path, model, optimizer, generator):
    checkpoint = torch.load(path, weights_only=True)
    model.load_state_dict(checkpoint["model"])
    optimizer.load_state_dict(checkpoint["optimizer"])
    generator.set_state(checkpoint["batches"])
    return checkpoint["step"]
