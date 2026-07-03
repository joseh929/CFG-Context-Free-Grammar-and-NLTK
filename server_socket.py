import socket
import threading

def handle_client(client_socket, addr):
    print(f"Connected to {addr}")

    message = client_socket.recv(1024).decode()
    print("Client says:", message)

    client_socket.send("Message received!".encode())
    client_socket.close()

# Create server
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 5000))
server.listen(5)

print("Server is running...")

while True:
    client_socket, addr = server.accept()

    # Create thread for each client
    thread = threading.Thread(target=handle_client, args=(client_socket, addr))
    thread.start()