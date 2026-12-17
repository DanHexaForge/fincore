import subprocess
import json
import os

print("CLIENT PID:", os.getpid())

process = subprocess.Popen(
    ["python3", "-u", "server.py"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True
)

print("SERVER PID:", process.pid)

requests = [
    {"account_id": "CASH001"},
    {"account_id": "BANK001"},
    {"account_id": "UNKNOWN"}
]

for request in requests:

    message = json.dumps(request)

    print("\nSending:", message)

    process.stdin.write(message + "\n")
    process.stdin.flush()

    response = process.stdout.readline()

    print("Received:", response.strip())

process.stdin.close()

process.wait()

print("\nServer exited:", process.returncode)