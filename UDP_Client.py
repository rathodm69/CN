import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_address = ('127.0.0.1', 12345)

while True:
    message = input("Enter message (type 'exit'): ")
    client_socket.sendto(message.encode(), server_address)

    if message.lower() == "exit":
        break

    data, _ = client_socket.recvfrom(1024)
    print("Server:", data.decode())

client_socket.close()