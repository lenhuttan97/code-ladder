"""Talk to server.py without a client library, to see what travels on the pipe."""
import json
import subprocess
import sys

META = {
    "io.modelcontextprotocol/protocolVersion": "2026-07-28",
    "io.modelcontextprotocol/clientCapabilities": {},
}


def send(server, request_id, method, **params):
    request = {"jsonrpc": "2.0", "id": request_id, "method": method, "params": {**params, "_meta": META}}
    server.stdin.write(json.dumps(request) + "\n")
    server.stdin.flush()
    return server.stdout.readline().strip()


if __name__ == "__main__":
    server = subprocess.Popen(
        [sys.executable, sys.argv[1] if len(sys.argv) > 1 else "server.py"],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True,
    )
    line = send(server, 1, "tools/call", name="get_order_status", arguments={"order_id": "A101"})
    print(json.dumps(json.loads(line)["result"], ensure_ascii=False, indent=2))
    server.stdin.close()
    server.wait(timeout=10)
