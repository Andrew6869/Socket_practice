import socket

# Создаем TCP-сокет
sock = socket.socket()

# Привязываем к порту 9090 на всех интерфейсах
sock.bind(('', 9090))

# Начинаем слушать (макс 1 соединение в очереди)
sock.listen(1)
print("server is listening")

# Принимаем соединение от клиента
conn, addr = sock.accept()
print("new client accepted", addr)

# Получаем данные (до 1024 байт)
data = conn.recv(1024)
print("received data", data.decode())

# Отправляем обратно (эхо)
conn.send(data)

# Закрываем соединение и сокет
conn.close()
sock.close()
