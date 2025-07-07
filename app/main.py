import socket



def main():
    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!")

    host = "127.0.0.1"
    port = 6379

    server_socket = socket.create_server((host,port), reuse_port=True)
    server_socket.listen()
    
    conn, _ = server_socket.accept()

    while True:

        recived_cmd = conn.recv(1024)  
        
        print(recived_cmd)


        if not recived_cmd:
            break   

        if recived_cmd == b"*1\r\n$4\r\nPING\r\n":
            conn.sendall(b"+PONG\r\n")
        else:
            conn.sendall("+ERROR\r\n".encode())

    conn.close()
    server_socket.close()
         

if __name__ == "__main__":
    main()
