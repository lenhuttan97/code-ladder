from fake_claude import FakeClaude
from llm import by_system, client_for
from patterns import CHECKS, chain, orchestrate, parallel_checks, route, vote


def show(name: str, replies: list, run) -> None:
    with FakeClaude(replies) as fake:
        result = run(client_for(fake))
    print(f"{name:14} {len(fake.requests)} lượt gọi -> {result!r}")


show("chaining", ["Xin lỗi quý khách về đơn DH-7.", "Xin lỗi vì đơn DH-7 trễ."],
     lambda c: chain(c, "Đơn DH-7 trễ"))
show("cổng chặn", ["Xin lỗi quý khách."], lambda c: chain(c, "Đơn trễ"))
show("routing", ["return", "Mình hướng dẫn bạn đổi hàng."], lambda c: route(c, "Áo chật quá"))
checks = by_system({CHECKS["privacy"]: "no", CHECKS["promise"]: "yes"})
show("sectioning", [checks] * 2, lambda c: parallel_checks(c, "Shop sẽ hoàn tiền cho bạn."))
show("voting", ["yes", "no", "yes"], lambda c: vote(c, "Chuyển khoản trước để nhận quà"))
plan = by_system({"Chia việc thành danh sách JSON các chuỗi.": '["giá", "tồn kho", "phí ship"]',
                  "Làm đúng một việc được giao.": "xong một việc",
                  "Gộp các kết quả thành một câu trả lời.": "Còn hàng, 99k, ship 20k."})
show("orchestrator", [plan] * 5, lambda c: orchestrate(c, "Báo giá máy xay"))
