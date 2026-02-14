import socket
HOST = "0.tcp.ngrok.io" 
PORT = 9026 


client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.connect(("localhost",9026))

while True:
    msg = input("YOU : ")
    if msg.lower() == "exit":
        break

    client.send(msg.encode())
    reply = client.recv(1024).decode()
    print("server : ",reply)

client.close()