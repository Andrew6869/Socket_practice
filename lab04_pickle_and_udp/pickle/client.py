import socket
import pickle

# Создаем объект для отправки
obj = {"name": "alice", "n": 42, "scores": [10, 20, 30]}

sock = socket.socket()
sock.connect(('localhost', 9090))

# Сериализуем объект в байты и отправляем
sock.send(pickle.dumps(obj))

# Получаем ответ и десериализуем
received = pickle.loads(sock.recv(4096))
print("echo:", received)

sock.close()
