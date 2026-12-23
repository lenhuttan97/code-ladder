"""Cổng quyền: code quyết công cụ nào được chạy, không phải mô hình."""
from dataclasses import dataclass, field

DANGEROUS = {"send_email", "delete_order", "refund"}
SAFE_DOMAINS = {"example.com"}


@dataclass
class Gate:
    allowed: set  # công cụ được cấp cho ĐÚNG việc này
    approve: object = lambda name, args: False  # hỏi người; mặc định là không
    log: list = field(default_factory=list)

    def check(self, name: str, args: dict) -> str:
        decision = self._decide(name, args)
        self.log.append((name, decision))
        return decision

    def _decide(self, name: str, args: dict) -> str:
        if name not in self.allowed:
            return "denied_not_granted"
        if name == "send_email":
            address = str(args.get("to", ""))
            if address.count("@") != 1 or address.split("@")[1].lower() not in SAFE_DOMAINS:
                return "denied_recipient"
        if name in DANGEROUS and not self.approve(name, args):
            return "denied_by_human"
        return "allowed"
