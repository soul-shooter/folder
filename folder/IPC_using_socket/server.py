import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(('localhost', 12345))
s.listen(1)
print("Server waiting for connection...")
conn, addr = s.accept()
print("Connected by", addr)

while True:
    data = conn.recv(1024).decode()
    if not data:
        break
    print("Received:", data)
    conn.sendall(f"Echo: {data}".encode())

conn.close()
s.close()
