from analyze import load, summarize

records = load("traffic.jsonl")
for version in ("v1", "v2"):
    group = [r for r in records if r["prompt_version"] == version]
    print(version, summarize(group))
