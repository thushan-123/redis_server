import socket
import threading

BUFFER_SIZE = 1024

def concurrent_users(client_socket:socket.socket):
    
    recived_cmd = client_socket.recv(BUFFER_SIZE)

    print(f"client send command : {recived_cmd}")

    if recived_cmd == b"*1\r\n$4\r\nPING\r\n":
        client_socket.sendall(b"+PONG\r\n")



def main():
    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from Redis will appear here! \r\n\n-----Developed_By_Thush-----\r\n ")

    host = "127.0.0.1"
    port = 6379

    server_socket = socket.create_server((host,port), reuse_port=True)
    server_socket.listen()
    
   

    while True:

        conn, _ = server_socket.accept()

        threading.Thread(target=concurrent_users, args=(conn,)).start()

         

if __name__ == "__main__":
    main()
