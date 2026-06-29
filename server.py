import socket 
import threading

host= "127.0.0.1"
port= 1234
listen_connect = 3
active_clients  = []

def listen_for_msg(client,username):
	while 1:
          message = client.recv(2048).decode("utf-8")
          print("SERVER RECEIVED:", repr(message))

          if message:
               final_msg = username + "~" + message
               print("SERVER SENDING:", repr(final_msg))
               send_msg_to_all(final_msg)

          if not message:
               print("message is empty")
               print(f"{username} disconected")
               break 
        
                
     
        
	    
            

def send_msg_to_client(client,message):
	client.sendall(message.encode())
	


def send_msg_to_all(message):
	for user in  active_clients:
		send_msg_to_client(user[1],message)

		
    

def client_handler(client):
    while 1:
        username  = client.recv(2048).decode("utf-8")
        if username:
            active_clients.append((username, client))
            break 
            
        if not username:
            print("username is empty")
            

    threading.Thread(target=listen_for_msg, args=(client, username, )).start()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        server.bind((host, port))
    except Exception as e:
        print(f"Unable to bind {host} with {port}")
        print(e)
        return
    server.listen(listen_connect)
    print(f"server is listening on {host}:{port}")
    
    while True:
        client, address = server.accept()
        print(f"client connected successfully")

        threading.Thread(target=client_handler,  args=(client,)).start()
        
if __name__ == "__main__":
    main()
        
