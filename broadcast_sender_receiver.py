#Sender.py
import socket

PORT = 5000

sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sender.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

message = input("Enter broadcast message: ")

sender.sendto(message.encode(), ('255.255.255.255', PORT))

print("Broadcast message sent.")

sender.close()



#receiver.py
import socket

PORT = 5000

receiver = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
receiver.bind(('', PORT))

print("Waiting for broadcast message...")

message, address = receiver.recvfrom(1024)

print("Received from:", address)
print("Message:", message.decode())

receiver.close()
