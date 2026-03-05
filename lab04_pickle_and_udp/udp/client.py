import socket

# Создаем UDP сокет
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Отправляем сообщение
sock.sendto(b"hello udp", ('localhost', 9091))

# Получаем ответ
data, addr = sock.recvfrom(1024)
print("echo:", data.decode())

sock.close()
