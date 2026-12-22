from wal import Crash, LoggedStore

store = LoggedStore()
store.memory = {"lan": 100, "minh": 50}
store.checkpoint()

store.transfer("lan", "minh", 30)
try:
    store.transfer("lan", "minh", 20, crash_before_commit=True)
except Crash:
    print("crash!")

print("disk  ", store.disk)
for record in store.log:
    print("log   ", record)

store.recover()
print("after recovery", store.memory)
