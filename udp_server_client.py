#server.py
import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(('127.0.0.1', 12346))
print("UDP Server listening...")

data, addr = server_socket.recvfrom(1024)
print(f"Received from {addr}: {data.decode()}")
server_socket.sendto("Hello from UDP Server!".encode(), addr)

#client.py
import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client_socket.sendto("Hello from UDP Client!".encode(), ('127.0.0.1', 12346))
response, addr = client_socket.recvfrom(1024)
print(f"Server response: {response.decode()}")