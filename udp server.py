# udp_server.py
import socket

# Create UDP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind to localhost and port
server_socket.bind(('127.0.0.1', 12345))
print("UDP Server is up and listening...")

while True:
    data, addr = server_socket.recvfrom(1024)
    print(f"Received from {addr}: {data.decode()}")
    response = "ACK: " + data.decode()
    server_socket.sendto(response.encode(), addr)