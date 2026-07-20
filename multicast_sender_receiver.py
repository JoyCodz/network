#Sender.py
import socket

MULTICAST_GROUP = '224.1.1.1'
PORT = 5001

sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

message = input("Enter multicast message: ")

sender.sendto(message.encode(), (MULTICAST_GROUP, PORT))

print("Multicast message sent.")

sender.close()



#receiver.py
import socket
import struct

MULTICAST_GROUP = '224.1.1.1'
PORT = 5001

receiver = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
receiver.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
receiver.bind(('', PORT))

group = socket.inet_aton(MULTICAST_GROUP)
mreq = struct.pack('4sL', group, socket.INADDR_ANY)

receiver.setsockopt(
    socket.IPPROTO_IP,
    socket.IP_ADD_MEMBERSHIP,
    mreq
)

print("Waiting for multicast message...")

message, address = receiver.recvfrom(1024)

print("Received from:", address)
print("Message:", message.decode())

receiver.close()
