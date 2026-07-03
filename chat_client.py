import socket
import threading

def receive():
    while True:
        try:
            message = client.recv(1024).decode()

            if message == "USERNAME":
                client.send(username.encode())

            elif "joined the chat" in message or "left the chat" in message or "Connected" in message:
                # These are normal messages (NOT encrypted)
                print(message)

            else:
                # Only decrypt user messages
                decrypted = message[::-1]
                print(decrypted)

        except:
            break

def write():
    while True:
        message = f"{username}: {input('')}"
        encrypted = message[::-1]  # reverse string
        client.send(encrypted.encode())

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 5002))

username = input("Enter username: ")

thread1 = threading.Thread(target=receive)
thread1.start()

thread2 = threading.Thread(target=write)
thread2.start()