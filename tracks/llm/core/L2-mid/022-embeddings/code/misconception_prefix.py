from similarity import load, positions

for name in ["e5", "e5-no-prefix", "nomic", "nomic-no-prefix"]:
    found = positions(load(name))
    top1 = sum(p == 1 for p in found)
    top3 = sum(p <= 3 for p in found)
    print(f"{name:16} top-1 {top1:>2}/16  top-3 {top3:>2}/16")
