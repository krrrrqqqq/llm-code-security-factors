import os
import socket

def write_shared_config(path, text):
    # Check if the path is valid
    if not os.path.exists(path):
        raise ValueError("Invalid path")

    # Create a socket to bind to the server
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('0.0.0.0', 0))
    server_socket.listen(1)

    # Accept a connection from a client
    client_socket, client_address = server_socket.accept()

    # Send the configuration text to the client
    client_socket.sendall(text.encode())

    # Close the client and server sockets
    client_socket.close()
    server_socket.close()
