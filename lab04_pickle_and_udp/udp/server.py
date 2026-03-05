import socket

# Создаем UDP сокет
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(('', 9091))
print("UDP server listening on port 9091")

while True:
    # Получаем данные и адрес отправителя
    data, addr = sock.recvfrom(1024)
    print(f"received from {addr}: {data.decode()}")
    
    # Отправляем обратно тому же адресу
    sock.sendto(data, addr)
