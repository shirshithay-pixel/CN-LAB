
import socket
import os

HOST = "127.0.0.1"
PORT = 5005

# Create UDP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind server to IP address and port
server_socket.bind((HOST, PORT))

print(f"UDP Server listening on {HOST}:{PORT}")

while True:
    # Receive filename from client
    filename, client_addr = server_socket.recvfrom(1024)
    filename = filename.decode()

    print(f"Client requested file: {filename}")

    # Check whether file exists
    if os.path.isfile(filename):

        with open(filename, "r") as f:
            data = f.read()

        # Send file contents to client
        server_socket.sendto(data.encode(), client_addr)

    else:
        server_socket.sendto(
            b"ERROR: File not found", client_addr
        )
