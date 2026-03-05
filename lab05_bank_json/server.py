import socket
import json


class Bank:
    """Хранит баланс счёта и предоставляет три операции."""

    def __init__(self, initial=0):
        self._balance = initial

    def balance(self):
        return self._balance

    def deposit(self, amount):
        self._balance += amount
        return self._balance

    def withdraw(self, amount):
        if amount <= self._balance:
            self._balance -= amount
            return self._balance
        return None  # недостаточно средств


PORT = 9092
bank = Bank(100)  # Начальный баланс 100

sock = socket.socket()
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(('', PORT))
sock.listen(1)
print(f"Bank server on port {PORT}, initial balance: {bank.balance()}")

while True:
    try:
        conn, addr = sock.accept()
        print("client", addr)

        # Принять байты и разобрать JSON
        data = conn.recv(1024).decode()
        req = json.loads(data)
        print(f"request: {req}")

        # Обработать запрошенное действие
        action = req.get("action")
        
        if action == "balance":
            reply = {"ok": True, "balance": bank.balance()}
        
        elif action == "deposit":
            amount = req.get("amount", 0)
            if amount > 0:
                bank.deposit(amount)
                reply = {"ok": True, "balance": bank.balance()}
            else:
                reply = {"ok": False, "error": "amount must be positive"}
        
        elif action == "withdraw":
            amount = req.get("amount", 0)
            if amount > 0:
                result = bank.withdraw(amount)
                if result is not None:
                    reply = {"ok": True, "balance": result}
                else:
                    reply = {"ok": False, "error": "insufficient funds", "balance": bank.balance()}
            else:
                reply = {"ok": False, "error": "amount must be positive"}
        
        else:
            reply = {"ok": False, "error": "unknown action"}

        # Отправить JSON-ответ
        response = json.dumps(reply)
        print(f"response: {response}")
        conn.send(response.encode())
        
        conn.close()
        print("connection closed")
        
    except Exception as e:
        print(f"error: {e}")
        conn.close()
