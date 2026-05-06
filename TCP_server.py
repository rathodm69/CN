import socket

host = '127.0.0.1'
port = 12346

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((host, port))
server_socket.listen(1)

print(f"Server started at {host}:{port}")
print("Waiting for connection...")

conn, addr = server_socket.accept()
print("Connected from:", addr)

while True:
    data = conn.recv(1024).decode()
    if not data:
        break

    if data.lower() == "exit":
        print("Client disconnected.")
        break

    print("Client:", data)
    response = "Server received: " + data
    conn.send(response.encode())

conn.close()
server_socket.close()