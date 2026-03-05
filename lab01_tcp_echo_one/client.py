import socket

# Создаем TCP-сокет
sock = socket.socket()

# Подключаемся к серверу
sock.connect(('localhost', 9090))

# Отправляем сообщение в байтах
sock.send(b"hello")

# Получаем ответ
data = sock.recv(1024)

# Закрываем соединение
sock.close()

# Выводим результат
print("echo", data.decode())
