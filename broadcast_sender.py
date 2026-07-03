import socket

PORT = 5001

# Create UDP socket
sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Enable broadcast
sender.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

while True:
    msg = input("Enter message: ")
    sender.sendto(msg.encode(), ('255.255.255.255', PORT))