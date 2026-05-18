import socket
import threading
from datetime import datetime

HOST = "127.1.0.1"
PORT = 6000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []

def broadcast(message, emisor):
    for client in clients:
        if client != emisor:
            try:
                client.send(message)
            except:
                clients.remove(client)

def manejar_cliente(conn, addr):
    clients.append(conn)
    print(f"Cliente conectado: {addr[0]}:{addr[1]}")

    while True:
        try:
            mensaje = conn.recv(1024).decode()

            if not mensaje:
                break

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"[{timestamp}] {addr[0]}:{addr[1]} -> '{mensaje}'")

            if mensaje.upper() == "SALIR":
                break

            broadcast(mensaje.encode(), conn)

        except:
            break

    if conn in clients:
        clients.remove(conn)
    conn.close()

while True:
    conn, addr = server.accept()
    thread = threading.Thread(target=manejar_cliente, args=(conn, addr))
    thread.start()