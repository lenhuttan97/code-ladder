# module: train, measure the loss, sample sentences and count the correct ones
import torch
import torch.nn.functional as F

from corpus import TO_ID, WORDS, all_sentences, split, stream
from model import TinyGPT

BLOCK, BATCH = 21, 32


def get_batch(data, generator):
    starts = torch.randint(len(data) - BLOCK, (BATCH,), generator=generator)
    x = torch.stack([data[s : s + BLOCK] for s in starts])
    y = torch.stack([data[s + 1 : s + BLOCK + 1] for s in starts])
    return x, y


def loss_on(model, x, y):
    return F.cross_entropy(model(x).flatten(0, 1), y.flatten())


@torch.no_grad()
def evaluate(model, data):
    model.eval()
    generator = torch.Generator().manual_seed(123)
    return sum(loss_on(model, *get_batch(data, generator)).item() for _ in range(10)) / 10


def run(steps, lr=3e-3, seed=0, every=100, keep=None):
    """Train a fresh model. Returns the model and a list of (step, train loss, validation loss)."""
    torch.manual_seed(seed)
    train_sentences, val_sentences = split()
    train_sentences = train_sentences[:keep]  # keep=None means all of them
    train_data, val_data = stream(train_sentences, 20000), stream(val_sentences, 4000, seed=1)
    model = TinyGPT(len(WORDS), BLOCK)
    optimizer = torch.optim.AdamW(model.parameters(), lr=lr)
    generator = torch.Generator().manual_seed(seed)
    history = [(0, evaluate(model, train_data), evaluate(model, val_data))]
    for step in range(1, steps + 1):
        model.train()
        optimizer.zero_grad()
        loss_on(model, *get_batch(train_data, generator)).backward()
        optimizer.step()
        if step % every == 0:
            history.append((step, evaluate(model, train_data), evaluate(model, val_data)))
    return model, history


@torch.no_grad()
def sample(model, count, temperature=1.0, seed=0):
    """Write `count` sentences, each starting right after a "."."""
    model.eval()
    generator = torch.Generator().manual_seed(seed)
    ids = torch.full((count, 1), TO_ID["."])
    for _ in range(7):
        logits = model(ids)[:, -1]
        next_ids = torch.multinomial((logits / temperature).softmax(dim=-1), 1, generator=generator)
        ids = torch.cat([ids, next_ids], dim=1)
    return [tuple(WORDS[i] for i in row[1:]) for row in ids.tolist()]


def score(sentences):
    """Share of sentences that are correct, and share that are correct and never seen in training."""
    correct, unseen = set(all_sentences()), set(split()[1])
    return (
        sum(s in correct for s in sentences) / len(sentences),
        sum(s in unseen for s in sentences) / len(sentences),
    )
