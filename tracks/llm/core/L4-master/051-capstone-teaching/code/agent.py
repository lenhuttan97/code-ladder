# module: the smallest agent worth showing to a beginner
STOCK = {"bút": 12, "vở": 0}


def check_stock(item):
    return STOCK.get(item, "không có mặt hàng này")


TOOLS = {"check_stock": check_stock}


def scripted_model(history):
    """A stand-in for the model: fixed rules, so the class can predict every step."""
    looked_up = {entry["item"]: entry["result"] for entry in history if entry["role"] == "tool"}
    if "vở" not in looked_up:
        return {"tool": "check_stock", "item": "vở"}
    if looked_up["vở"] == 0 and "bút" not in looked_up:
        return {"tool": "check_stock", "item": "bút"}
    return {"answer": f"Vở đã hết, bút còn {looked_up['bút']} cái."}


def run(model, question, max_steps=5, show=print):
    history = [{"role": "user", "text": question}]
    for step in range(1, max_steps + 1):
        decision = model(history)
        if "answer" in decision:
            show(f"{step}. model answers: {decision['answer']}")
            return decision["answer"]
        result = TOOLS[decision["tool"]](decision["item"])
        show(f"{step}. model asks {decision['tool']}({decision['item']!r}), program returns {result!r}")
        history.append({"role": "tool", "item": decision["item"], "result": result})
    show("stopped: too many steps")
    return None
