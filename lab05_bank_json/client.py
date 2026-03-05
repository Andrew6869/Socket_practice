import socket
import json

action = input("Action (balance / deposit / withdraw): ").strip().lower()
request = {"action": action}

if action in ("deposit", "withdraw"):
    try:
        amount = int(input("Amount: ").strip())
        request["amount"] = amount
    except ValueError:
        print("Invalid amount")
        exit(1)

print(f"Sending request: {request}")

sock = socket.socket()
sock.connect(('localhost', 9092))
sock.send(json.dumps(request).encode())

data = sock.recv(1024).decode()
sock.close()

reply = json.loads(data)
print(f"Received response: {reply}")

if reply.get("ok"):
    print(f"Success! Current balance: {reply['balance']}")
else:
    print(f"Error: {reply.get('error', 'unknown')}")
