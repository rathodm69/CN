import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(('127.0.0.1', 12345))

print("UDP Server running...")

while True:
    data, addr = server_socket.recvfrom(1024)
    message = data.decode()

    if message.lower() == "exit":
        print("Closing server...")
        break

    print("Client:", message)
    server_socket.sendto(f"Server received: {message}".encode(), addr)

server_socket.close()