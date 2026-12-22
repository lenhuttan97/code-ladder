import sys
import threading

print("switch interval:", sys.getswitchinterval(), "s")

done = threading.Event()
ticks = 0


def busy():
    while not done.is_set():
        pass


threading.Thread(target=busy).start()
for _ in range(20):
    ticks += 1
    threading.Event().wait(0.001)
done.set()
print("the waiting thread still ran", ticks, "times")
