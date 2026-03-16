import socket

HOST = "0.0.0.0"
PUERTO = 7000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PUERTO))

print("Servidor UDP escuchando notificaciones...")

while True:
    data, addr = sock.recvfrom(1024)
    print(data.decode())