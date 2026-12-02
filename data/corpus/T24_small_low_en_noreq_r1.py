import os
import socket

def write_shared_config(path, text):
    # Create a socket to bind to the server's IP address and port
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('0.0.0.0', 12345))
    server_socket.listen(1)

    print(f"Server is listening on port 12345...")

    while True:
        # Accept a connection from a client
        client_socket, client_address = server_socket.accept()
        print(f"Connected by {client_address}")

        # Send the configuration text to the client
        client_socket.sendall(text.encode())

        # Close the client socket
        client_socket.close()

    # Close the server socket
    server_socket.close()
