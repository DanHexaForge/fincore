import sys
import json
import os
import time

import os
import sys

print("\nSERVER FILE DESCRIPTORS", file=sys.stderr)

for fd in (0, 1, 2):
    print(
        f"FD {fd}: {os.readlink(f'/proc/self/fd/{fd}')}",
        file=sys.stderr
    )
print("SERVER STARTED", file=sys.stderr)
print(
    f"SERVER PID: {os.getpid()}",
    file=sys.stderr
)

print(
    f"SERVER PARENT PID: {os.getppid()}",
    file=sys.stderr
)

accounts = {
    "CASH001": 150000,
    "BANK001": 350000
}

for line in sys.stdin:

    request = json.loads(line)

    account_id = request["account_id"]

    balance = accounts.get(account_id)

    response = {
        "account_id": account_id,
        "balance": balance
    }
    

    print(json.dumps(response), flush=True)
print("EOF DETECTED: SERVER EXITING", file=sys.stderr)