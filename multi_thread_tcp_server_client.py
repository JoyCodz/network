#Server.py
import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)

print("Server started...")
print("Waiting for clients...\n")


def handle_client(conn, addr):
    print(f"New Client Connected: {addr[0]}:{addr[1]}")

    while True:
        try:
            message = conn.recv(1024).decode()

            if not message:
                break

            print(f"Client {addr[0]} says: {message}")

            conn.send("Message Received Successfully".encode())

        except:
            break

    print(f"Client {addr[0]} Disconnected\n")

    conn.close()


while True:
    conn, addr = server.accept()

    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()



#client.py
import socket

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((HOST, PORT))

while True:

    message = input("Enter Message (type exit to quit): ")

    if message.lower() == "exit":
        break

    client.send(message.encode())

    reply = client.recv(1024).decode()

    print("Server:", reply)

client.close()
