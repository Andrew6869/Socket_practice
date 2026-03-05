import socket

sock = socket.socket()
sock.bind(('', 9090))
sock.listen(1)
print("server is listening")

while True:  # Бесконечный цикл для приема новых клиентов
    conn, addr = sock.accept()
    print("new client accepted", addr)
    
    while True:  # Цикл обработки сообщений от текущего клиента
        data = conn.recv(1024)
        if not data:  # Клиент закрыл соединение
            break
        
        print("received", data.decode())
        
        if data.strip().lower() == b"exit":
            break
        
        conn.send(data)
    
    conn.close()
    print("client left, waiting for next")
