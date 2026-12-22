import sys
import threading


def work():
    raise ValueError("bad file")


threading.excepthook = lambda args: print("in the thread:", args.exc_type.__name__, args.exc_value)
thread = threading.Thread(target=work)
thread.start()
thread.join()
print("main program continues, exit code will be 0")
