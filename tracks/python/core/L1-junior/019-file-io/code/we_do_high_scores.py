from pathlib import Path


def load_scores(path):
    scores = []
    try:
        with open(path, encoding="utf-8") as file:
            for line in file:
                scores.append(int(line))
    except FileNotFoundError:
        return []
    return scores


def save_scores(path, scores):
    with open(path, "w", encoding="utf-8") as file:
        for score in scores:
            file.write(f"{score}\n")


path = Path("scores.txt")
print("Lần đầu:", load_scores(path))
save_scores(path, [90, 75])
print("Đọc lại:", load_scores(path))
