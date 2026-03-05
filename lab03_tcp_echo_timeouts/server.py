import socket

sock = socket.socket()
# Разрешаем повторное использование порта
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(('', 9090))
sock.listen(1)
print("server is listening on 9090")

while True:
    try:
        # Таймаут на accept() - 30 секунд
        sock.settimeout(30)
        conn, addr = sock.accept()
        # Убираем таймаут для accept()
        sock.settimeout(None)
        
        # Таймаут на recv() - 60 секунд для этого соединения
        conn.settimeout(60)
        print("new client", addr)
        
        while True:
            try:
                data = conn.recv(1024)
            except socket.timeout:
                print("timeout, closing connection")
                break
                
            if not data:
                break
                
            print("received", data.decode())
            
            if data.strip().lower() == b"exit":
                break
                
            conn.send(data)
        
        conn.close()
        print("client left")
        
    except socket.timeout:
        print("no client for 30 seconds, listening again")
    except KeyboardInterrupt:
        print("server stop")
        break

sock.close()
