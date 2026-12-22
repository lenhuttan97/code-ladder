from merge3 import merge_files

base = {"menu": "tea", "hours": "8-17", "old": "x", "phone": "1"}
ours = {"menu": "tea, milk", "hours": "8-17", "phone": "2"}
theirs = {"menu": "tea", "hours": "8-18", "old": "x", "phone": "3", "map": "new"}

merged, conflicts = merge_files(base, ours, theirs)
print("merged:   ", merged)
print("conflicts:", conflicts)
