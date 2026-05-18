import socket
import threading

HOST = "127.1.0.1"
PORT = 6000

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((HOST, PORT))

def recibir_mensajes():
    while True:
        try:
            mensaje = cliente.recv(1024).decode()
            if not mensaje:
                print("El servidor cerró la conexión.")
                break
            print(f"\n{mensaje}")
        except:
            print("Se perdió la conexión con el servidor.")
            break

def enviar_mensajes():
    while True:
        mensaje = input("Escribe un mensaje: ")

        cliente.send(mensaje.encode())

        if mensaje.upper() == "SALIR":
            print("Te desconectaste del chat.")
            break

hilo_recibir = threading.Thread(target=recibir_mensajes, daemon=True)
hilo_recibir.start()

print("Conectado al chat. Escribe SALIR para desconectarte.")
enviar_mensajes()

cliente.close()