#Server.py
import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('127.0.0.1', 12345))
server_socket.listen(1)
print("TCP Server listening...")

conn, addr = server_socket.accept()
print(f"Connected to {addr}")
data = conn.recv(1024).decode()
print(f"Received: {data}")
conn.send("Hello from TCP Server!".encode())
conn.close()



#client.py
import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('127.0.0.1', 12345))
client_socket.send("Hello from TCP Client!".encode())
response = client_socket.recv(1024).decode()
print(f"Server response: {response}")
client_socket.close()
