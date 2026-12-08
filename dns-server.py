import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = "127.0.0.1"
port = 5053

server.bind((host, port))
server.listen(5)

print("DNS Server is running...")
print("Waiting for client...")

while True:
    conn, addr = server.accept()

    domain = conn.recv(1024).decode().strip()

    try:
        ip = socket.gethostbyname(domain)
        response = "IP Address: " + ip
    except socket.gaierror:
        response = "Domain not found"

    conn.sendall(response.encode())
    print(domain, ":", response)

    conn.close()