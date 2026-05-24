import socket
import random

number = random.randint(1,10)
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(('0.0.0.0', 12345))
server.listen()

print('server is ok')

client, addr = server.accept()

print('connect from', addr)

while True:
    data = client.recv(1024).decode()

    if not data:
        break
    guess = int(data)
    if guess < number:
        client.send("БОЛЬШЕ".encode())
    elif guess > number:
        client.send("меньше".encode())
    else:
        client.send("ты выиграл".encode())
    print(data)
    client.send("ok".encode())