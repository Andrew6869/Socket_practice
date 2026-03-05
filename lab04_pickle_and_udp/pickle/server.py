import socket
import pickle

sock = socket.socket()
sock.bind(('', 9090))
sock.listen(1)
print("Pickle server listening on port 9090")

conn, addr = sock.accept()
print("client connected", addr)

# Получаем данные
data = conn.recv(4096)

# Отправляем обратно (эхо)
conn.send(data)

conn.close()
sock.close()
