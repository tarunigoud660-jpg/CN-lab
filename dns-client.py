import socket

host = "127.0.0.1"
port = 5053

while True:
    domain = input("Enter domain name (or exit): ")

    if domain.lower() == "exit":
        break

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((host, port))
        client.sendall(domain.encode())

        response = client.recv(1024).decode()
        print("Server Response:", response)

    except ConnectionRefusedError:
        print("Start the server first!")

    finally:
        client.close()