import socket
import threading 
import tkinter as tk 
from gui import joe
from tkinter import messagebox




host = "127.0.0.1"
port = 1234



#def connect():
#    print('button is working')

#def send_message():
#   print("sending message")

def listen_for_message_from_server(client,add_message):
    while 1:
        message  = client.recv(2048).decode("utf-8")
        print("CLIENT RECEIVED:", repr(message))
        if message:
            username  = message.split("~")[0]
            content = message.split("~")[1]
            add_message(username, content)
        if not message:
            print("message is empty")

#def send_message_to_server(client,message):
#    while 1:
#        message = input("Enter your message:")
#       if message:
#            client.sendall(message.encode())
#        if not message:
#           print("enter is empty")
#            exit(0)

def connect_to_server(username,add_message):
    client  = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect((host,port))
        print(f"connected to the sever at {host}:{port}")
    except Exception as e:
        print(" connection error", e)
        exit(0)

    
    client.sendall(username.encode())

    threading.Thread(
        target=listen_for_message_from_server,
        args=(client,add_message),
        daemon=True
        ).start()
         

    return client
    


#def communicate_to_server(client):
#    username = input("enter your username:")
#    if username:
#        client.sendall(username.encode())
#    if not username:
#        print("username is empty")
#        exit(0)
#    threading.Thread(target=listen_for_message_from_server, args=(client,)).start()
#    
#    send_message_to_server(client)

def send_to_server(client,message):
    client.sendall(message.encode())

def main():

    #root.mainloop()
 
    global add_message
    
    #communicate_to_server(client)

    add_message = joe(connect_to_server, send_to_server)




    

if __name__ == "__main__":
    main()

