
import socket

HOST = "127.0.0.1"
PORT = 5005

# Create UDP client socket
client_socket = socket.socket(
    socket.AF_INET, socket.SOCK_DGRAM
)

# Read filename from user
filename = input("Enter filename to request: ")

# Send filename to server
client_socket.sendto(
    filename.encode(), (HOST, PORT)
)

# Receive file contents from server
data, _ = client_socket.recvfrom(4096)

print("\n--- File Content ---")
print(data.decode())

# Close socket
client_socket.close()
