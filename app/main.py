import socket
import threading

BUFFER_SIZE = 1024

def concurrent_users(client_socket:socket.socket):

    try:
        
        while True:

            recived_cmd = client_socket.recv(BUFFER_SIZE)

            # client set if not data    close to the client connection
            if not recived_cmd:
                break

            print(f"client send command : {recived_cmd}")


            # handle client ping commnd
            if recived_cmd.startswith(b"*1\r\n$4\r\nPING\r\n"):
                client_socket.sendall(b"+PONG\r\n")
            else:
                client_socket.sendall(b"-ERR unknown command\r\n")

    except Exception as e:
        print(f"ERROR - {e}")

    finally:
        client_socket.close()
    
    



def main():
    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from Redis will appear here! \r\n\n-----Developed_By_Thush-----\r\n ")

    host = "127.0.0.1"
    port = 6379

    server_socket = socket.create_server((host,port), reuse_port=True)

    server_socket.listen()
    
    print(f"Server Listen Port: {port}")

    while True:

        conn, _ = server_socket.accept()

        threading.Thread(target=concurrent_users, args=(conn,), daemon=True).start()

         

if __name__ == "__main__":
    main()
