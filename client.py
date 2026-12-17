import subprocess
import json
import os
print("CLIENT PID:", os.getpid())

process = subprocess.Popen(
    ["python3", "server.py"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True
)
print("CHILD SERVER PID:", process.pid)

request = {
    "account_id": "CASH001"
}

message = json.dumps(request) + "\n"

response, errors = process.communicate(
    input=message
)

print("Server response:", response)