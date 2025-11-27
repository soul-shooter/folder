import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(('localhost', 12345))

while True:
    msg = input("Enter message: ")
    if msg.lower() == 'exit':
        break
    s.sendall(msg.encode())
    data = s.recv(1024).decode()
    print("Server replied:", data)

s.close()
