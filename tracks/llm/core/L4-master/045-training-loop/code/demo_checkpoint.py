import tempfile
from pathlib import Path

import torch

from data import splits
from trainer import load, new_run, save, train

torch.set_num_threads(1)
data, _ = splits()


def same(a, b):
    return all(torch.equal(x, y) for x, y in zip(a.state_dict().values(), b.state_dict().values()))


with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "checkpoint.pt"
    model, optimizer, generator = new_run()
    train(model, optimizer, generator, data, 50)
    save(path, model, optimizer, generator, step=50)
    train(model, optimizer, generator, data, 50)  # 100 steps without stopping

    resumed, resumed_optimizer, resumed_generator = new_run(seed=99)
    print("loaded step:", load(path, resumed, resumed_optimizer, resumed_generator))
    train(resumed, resumed_optimizer, resumed_generator, data, 50)
    print("full checkpoint gives the same weights:", same(model, resumed))

    for part in ("optimizer", "batches"):
        other, other_optimizer, other_generator = new_run(seed=99)
        checkpoint = torch.load(path, weights_only=True)
        other.load_state_dict(checkpoint["model"])
        if part != "optimizer":
            other_optimizer.load_state_dict(checkpoint["optimizer"])
        if part != "batches":
            other_generator.set_state(checkpoint["batches"])
        train(other, other_optimizer, other_generator, data, 50)
        print(f"without the {part} state, same weights:", same(model, other))
