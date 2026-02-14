import socket
import threading

def handle_client(client,address):
    print(f"[NEW CONNECTION]{address}")

    while True:
        try:
            data = client.recv(1024).decode()
            if not data:
                break
            print(f"[{address}]{data}")
            client.sendall("MESSAGE RECEIVED ".encode())
        except:
            break
    print(f"[DISCONNECTED]{address}")
    client.close()

server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind(("0.0.0.0",9026))
server.listen()

print("[SERVER STARTED !] waiting for connection........")
while True:
    client,address = server.accept()
    thread = threading.Thread(
        target = handle_client ,
        args = ( client,address)
    )
    thread.start()
print(f"[ACTIVE CONNECTIONS]{threading.active_count()-1}")