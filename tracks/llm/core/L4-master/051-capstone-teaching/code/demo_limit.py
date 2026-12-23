from agent import run


def stubborn_model(history):
    return {"tool": "check_stock", "item": "vở"}


run(stubborn_model, "Shop còn vở không?", max_steps=3)
