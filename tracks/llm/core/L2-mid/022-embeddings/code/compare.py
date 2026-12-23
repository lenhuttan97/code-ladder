from similarity import load, positions

print(f"{'model':16} top-1  top-3")
for name in ["nomic", "e5"]:
    found = positions(load(name))
    top1 = sum(p <= 1 for p in found)
    top3 = sum(p <= 3 for p in found)
    print(f"{name:16} {top1:>2}/{len(found)}  {top3:>2}/{len(found)}")
