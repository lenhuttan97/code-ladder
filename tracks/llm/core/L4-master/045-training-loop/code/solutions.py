# module: solutions for the exercises
import torch

from data import get_batch
from trainer import BATCH, BLOCK, loss_on


@torch.no_grad()
def estimate_loss(model, data, batches=10, seed=123):
    """Mean loss on fixed batches. Puts the model back in the mode it was in."""
    was_training = model.training
    model.eval()
    generator = torch.Generator().manual_seed(seed)
    total = sum(loss_on(model, *get_batch(data, BLOCK, BATCH, generator)).item() for _ in range(batches))
    model.train(was_training)
    return total / batches


def learning_rate(step, warmup, peak):
    """Rise linearly to `peak` during the first `warmup` steps, then stay there."""
    return peak * min(1.0, (step + 1) / warmup)


def clipped_step(model, optimizer, loss, max_norm=1.0):
    """One update with the gradient norm limited to max_norm. Returns the norm before clipping."""
    optimizer.zero_grad()
    loss.backward()
    norm = torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm)
    optimizer.step()
    return norm.item()
