"""The waiting times in the lesson are real; check their size, not the exact number."""
import re
import subprocess
import sys


def seconds(script):
    out = subprocess.run([sys.executable, script], capture_output=True, text=True, check=True).stdout
    return [float(value) for value in re.findall(r"([\d.]+) giây", out)]


[sync_wait] = seconds("sync_demo.py")
[async_wait, all_done] = seconds("async_demo.py")
assert sync_wait >= 0.6, sync_wait
assert async_wait < 0.3, async_wait
assert all_done >= 0.6, all_done
print("ok test_waiting")
