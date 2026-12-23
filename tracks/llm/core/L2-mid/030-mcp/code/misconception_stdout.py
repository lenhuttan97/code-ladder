import json
import subprocess
import sys

from wire import send

server = subprocess.Popen(
    [sys.executable, "noisy_server.py"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
    stderr=subprocess.PIPE, text=True,
)
first_line = send(server, 1, "tools/call", name="ping", arguments={})
print("dòng 1 trên stdout:", first_line)
try:
    json.loads(first_line)
except json.JSONDecodeError as error:
    print("JSONDecodeError:", error.msg)
print("dòng 2 trên stdout:", server.stdout.readline()[:50], "...")
server.stdin.close()
print("trên stderr:", [line for line in server.stderr.read().splitlines() if "ping" in line])
server.wait(timeout=10)
