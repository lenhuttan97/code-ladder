import sys


def inner():
    frame = sys._getframe()
    while frame:
        names = sorted(frame.f_locals) if frame.f_back and frame.f_code.co_name != "<module>" else "(module names)"
        print(frame.f_code.co_name, "line", frame.f_lineno, "locals", names)
        frame = frame.f_back if frame.f_code.co_name != "<module>" else None


def outer(order_id):
    status = "new"
    inner()


outer(7)
