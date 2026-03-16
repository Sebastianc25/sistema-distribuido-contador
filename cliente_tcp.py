import socket

HOST = "localhost"
PORT = 5000

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:

    cliente.connect((HOST, PORT))
    print("Conectado al servidor")

    while True:

        comando = input("Ingrese comando (INCREMENTAR / CONSULTAR / SALIR): ")

        cliente.send(comando.encode())

        respuesta = cliente.recv(1024).decode()

        print("Servidor:", respuesta)

        if comando == "SALIR":
            break

except:

    print("Error de conexion")

finally:

    cliente.close()