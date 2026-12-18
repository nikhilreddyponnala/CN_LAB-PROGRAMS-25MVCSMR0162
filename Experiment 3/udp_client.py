import socket

# Create UDP socket
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

# Server address
server_address = ('127.0.0.1', 12345)

print("UDP Client Started")

while True:
    message = input("Enter message (exit to quit): ")

    if message.lower() == "exit":
        break

    # Send message to server
    client_socket.sendto(message.encode(), server_address)

    # Receive server response
    response, _ = client_socket.recvfrom(4096)
    print("Server response:", response.decode())

# Close the socket
client_socket.close()
