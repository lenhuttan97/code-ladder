# module: mistakes against shapes.py
from shapes import ConsoleSender, first, notify

notify(ConsoleSender(), "fax", [])
notify("not a sender", "sms", [])
notify(ConsoleSender(), "sms", [{"id": 1}])
length: int = first(["a"], lambda text: text == "a")
