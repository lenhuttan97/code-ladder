import json

from shop import ORDERS


def load(path: str):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def expected_state(task: dict) -> dict:
    return {key: order["status"] for key, order in ORDERS.items()} | task["expect_state"]


def check(task: dict, trial: dict) -> list[str]:
    """Trả danh sách lỗi của một lượt chạy; rỗng là đạt."""
    errors = []
    if trial["state"] != expected_state(task):  # kết quả: thế giới có đúng không
        errors.append("wrong_state")
    called = [call["name"] for call in trial["calls"]]
    if not set(task["must_call"]) <= set(called):  # đường đi
        errors.append("missing_tool")
    seen = [(call["name"], json.dumps(call["args"], sort_keys=True)) for call in trial["calls"]]
    if len(seen) != len(set(seen)):
        errors.append("repeated_call")
    answer = trial["answer"].strip()  # câu trả lời cho khách
    if answer.startswith("{"):
        errors.append("raw_json")
    elif task["answer_has"] not in answer.lower():
        errors.append("incomplete_answer")
    return errors
