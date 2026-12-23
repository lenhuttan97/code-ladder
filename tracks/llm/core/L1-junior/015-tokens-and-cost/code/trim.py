def trim(messages: list, budget: int, count) -> list:
    """Bỏ cặp hỏi-đáp cũ nhất tới khi vừa ngân sách. Câu hỏi mới nhất luôn được giữ.

    messages luân phiên user, assistant và kết thúc bằng user; count(messages) trả số token.
    """
    kept = list(messages)
    while len(kept) > 1 and count(kept) > budget:
        kept = kept[2:]
    return kept


def rough_count(messages: list) -> int:
    return sum(len(m["content"]) for m in messages) // 4


if __name__ == "__main__":
    history = []
    for turn in range(1, 5):
        history += [{"role": "user", "content": f"Câu hỏi {turn}. " + "x" * 80},
                    {"role": "assistant", "content": f"Trả lời {turn}. " + "y" * 120}]
    history.append({"role": "user", "content": "Câu hỏi 5."})

    for budget in (1000, 150, 10):
        kept = trim(history, budget, rough_count)
        print(f"ngân sách {budget:4}: giữ {len(kept)} tin, {rough_count(kept)} token, mở đầu: {kept[0]['content'][:10]!r}")
