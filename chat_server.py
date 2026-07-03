import socket
import threading

clients = []
usernames = []

def broadcast(message):
    for client in clients:
        client.send(message)

def handle_client(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            index = clients.index(client)
            clients.remove(client)
            username = usernames[index]
            usernames.remove(username)
            broadcast(f"{username} left the chat".encode())
            client.close()
            break

def receive():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("localhost", 5002))
    server.listen(5)

    print("Chat server running...")

    while True:
        client, addr = server.accept()
        print(f"Connected with {addr}")

        client.send("USERNAME".encode())
        username = client.recv(1024).decode()

        usernames.append(username)
        clients.append(client)

        print(f"{username} joined the chat")

        broadcast(f"{username} joined the chat".encode())
        client.send("Connected to server!".encode())

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

receive()