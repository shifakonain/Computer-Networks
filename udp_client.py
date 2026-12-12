import socket

# Create UDP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client_socket.settimeout(5)

# Server address
server_address = ("127.0.0.1", 12345)

print("UDP Client Started")

try:
    while True:
        message = input("Enter message (exit to quit): ").strip()

        if message.lower() == "exit":
            break

        if not message:
            continue

        # Send message to server
        client_socket.sendto(message.encode(), server_address)

        # Receive server response
        response, server = client_socket.recvfrom(1024)
        print("Server Response:", response.decode())
except (socket.timeout, OSError) as error:
    print("Client Error:", error)
finally:
    client_socket.close()