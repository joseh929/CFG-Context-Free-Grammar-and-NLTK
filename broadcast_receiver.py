import socket

PORT = 5001

receiver = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind to all interfaces
receiver.bind(('', PORT))

print("Listening for broadcast messages...")

while True:
    message, addr = receiver.recvfrom(1024)
    print(f"Received from {addr}: {message.decode()}")