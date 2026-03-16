import socket
import threading

HOST = "0.0.0.0"
PUERTO_TCP = 5000

UDP_HOST = "localhost"
UDP_PORT = 7000

contador = 0
lock = threading.Lock()

udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

def enviar_notificacion(valor):
    mensaje = f"Evento: Contador actualizado a: {valor}"
    udp_socket.sendto(mensaje.encode(), (UDP_HOST, UDP_PORT))


def manejar_cliente(conn, addr):
    global contador

    print(f"Cliente conectado: {addr}")

    try:
        while True:

            data = conn.recv(1024).decode().strip()

            if not data:
                break

            if data == "INCREMENTAR":

                with lock:
                    contador += 1
                    valor = contador

                enviar_notificacion(valor)

                conn.send(f"Contador incrementado: {valor}\n".encode())

            elif data == "CONSULTAR":

                conn.send(f"Valor actual: {contador}\n".encode())

            elif data == "SALIR":

                conn.send("Desconectando\n".encode())
                break

            else:

                conn.send("Comando no valido\n".encode())

    except:
        print("Cliente desconectado abruptamente")

    finally:
        conn.close()
        print("Cliente desconectado")


def iniciar_servidor():

    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind((HOST, PUERTO_TCP))
    servidor.listen()

    print("Servidor TCP escuchando...")

    while True:

        conn, addr = servidor.accept()

        hilo = threading.Thread(target=manejar_cliente, args=(conn, addr))
        hilo.start()


if __name__ == "__main__":
    iniciar_servidor()