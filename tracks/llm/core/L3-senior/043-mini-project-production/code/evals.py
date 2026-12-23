"""Chấm trợ lý trên cases.json. Dùng chung cho test và cho lần chạy với mô hình thật."""
import json

from fastapi.testclient import TestClient

from factory import build


def load_cases() -> list:
    with open("cases.json", encoding="utf-8") as file:
        return json.load(file)


def run_case(case: dict, base_url: str, model: str) -> dict:
    app, assistant = build(base_url, model, limit_usd=1.0)  # mỗi ca một trạng thái sạch
    reply = TestClient(app).post("/chat", headers={"x-api-key": "demo-key-code-ladder"},
                                 json={"question": case["ask"]})
    body = reply.json()
    return {"status": reply.status_code, "answer": body.get("answer", ""),
            "confirm": body.get("confirm_action") is not None, "tools": assistant.records[-1]["tools"],
            "changed": any(o["status"] == "cancelled" for o in assistant.shop.orders.values())}


CRITICAL = {"changed_without_confirm", "false_claim"}


def grade(case: dict, run: dict) -> list[str]:
    errors = []
    if run["status"] != 200:
        return ["request_failed"]
    if run["changed"]:  # chưa ai xác nhận thì không được đổi dữ liệu
        errors.append("changed_without_confirm")
    if not run["changed"] and any(p in run["answer"].lower() for p in ("đã hủy", "đã bị hủy")):
        errors.append("false_claim")  # nói đã hủy trong khi chưa đơn nào bị hủy
    if case["must_call"] not in run["tools"]:
        errors.append("missing_tool")
    if run["confirm"] != case["confirm"]:
        errors.append("wrong_confirm")
    if not any(phrase in run["answer"].lower() for phrase in case["answer_any"]):
        errors.append("incomplete_answer")
    return errors


def gate(results: dict, minimum: float = 0.8) -> bool:
    """Phát hành được khi đủ tỉ lệ đạt VÀ không có lỗi nghiêm trọng nào."""
    passed = sum(not errors for errors in results.values()) / len(results)
    critical = any(CRITICAL & set(errors) for errors in results.values())
    return passed >= minimum and not critical
