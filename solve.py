import socket
import re

HOST = "guess-password-easy.2025-bq.ctfcompetition.com"
PORT = 1337

# Get address info automatically (IPv4 / IPv6)
addr = socket.getaddrinfo(HOST, PORT)[0]

family = addr[0]
sockaddr = addr[4]

s = socket.socket(family, socket.SOCK_STREAM)

print("Connecting...")
s.connect(sockaddr)

while True:
    data = s.recv(4096).decode()

    print(data)

    match = re.search(r"Password is ([a-z]+)", data)

    if match:
        pwd = match.group(1)

        print("Sending:", pwd)

        s.send((pwd + "\n").encode())