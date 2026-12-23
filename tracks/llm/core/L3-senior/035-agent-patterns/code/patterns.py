import json
from concurrent.futures import ThreadPoolExecutor

from llm import ask


def chain(client, order_note: str) -> str | None:
    """Hai bước nối tiếp, có cổng kiểm tra bằng code ở giữa."""
    draft = ask(client, "Viết thư xin lỗi khách, có mã đơn.", order_note)
    if "DH-" not in draft:  # cổng: không đạt thì dừng, khỏi tốn bước sau
        return None
    return ask(client, "Rút thư còn tối đa hai câu, giữ mã đơn.", draft)


ROUTES = {"shipping": "Bạn lo việc giao hàng.", "return": "Bạn lo việc đổi trả."}


def route(client, message: str) -> str:
    """Phân loại rồi chuyển tới prompt chuyên; nhãn lạ thì chuyển người."""
    label = ask(client, "Trả lời một nhãn: shipping, return, other.", message).lower()
    if label not in ROUTES:
        return "chuyển nhân viên"
    return ask(client, ROUTES[label], message)


CHECKS = {
    "privacy": "Câu trả lời có lộ số điện thoại hay địa chỉ không? yes hoặc no.",
    "promise": "Câu trả lời có hứa hoàn tiền không? yes hoặc no.",
}


def parallel_checks(client, reply: str) -> list[str]:
    """Chia phần: mỗi lượt soi một lỗi, chạy cùng lúc."""
    with ThreadPoolExecutor() as pool:
        futures = {name: pool.submit(ask, client, system, reply) for name, system in CHECKS.items()}
    return [name for name, future in futures.items() if future.result().lower() != "no"]


def vote(client, question: str, times: int = 3) -> bool:
    """Bỏ phiếu: cùng một câu hỏi nhiều lần, đa số thắng."""
    with ThreadPoolExecutor() as pool:
        answers = list(pool.map(lambda _: ask(client, "Tin này có phải lừa đảo? yes hoặc no.", question), range(times)))
    return sum(a.lower() == "yes" for a in answers) * 2 > times


def orchestrate(client, task: str, max_workers: int = 4) -> str:
    """Điều phối: mô hình chia việc lúc chạy, không biết trước có mấy việc."""
    plan = ask(client, "Chia việc thành danh sách JSON các chuỗi.", task)
    subtasks = json.loads(plan)[:max_workers]  # trần cứng do code giữ
    with ThreadPoolExecutor() as pool:
        results = list(pool.map(lambda sub: ask(client, "Làm đúng một việc được giao.", sub), subtasks))
    return ask(client, "Gộp các kết quả thành một câu trả lời.", "\n".join(results))
