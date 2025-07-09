import socket
import threading
import sys
import signal


from . import DarkWizardEncodeDecode
from . import DataStore

BUFFER_SIZE = 1024

def signal_to_terminate(sig ,frame):
    #print(f"Terminate the program {sig}")
    sys.exit(0)


# SIGINT  -> ctrl + c

signal.signal(signal.SIGINT,signal_to_terminate)    # attach to signal

# create the datasource object
db_cash: DataStore.DataStore = DataStore.DataStore()



# The SET command is used to set a key to a value. The GET command is used to retrieve the value of a key

def concurrent_users(client_socket:socket.socket):

    try:
        
        while True:

            recived_cmd = client_socket.recv(BUFFER_SIZE)

            # client set if not data  close to the client connection
            if not recived_cmd:
                break

            print(f"client send command : {DarkWizardEncodeDecode.wizard_decode(recived_cmd)}")

            cmd_decode: list = DarkWizardEncodeDecode.wizard_decode(recived_cmd)

            # handle client ping commnd   b"*1\r\n$4\r\nPING\r\n"
            if "PING" == cmd_decode[0].upper():
                client_socket.sendall(b"+PONG\r\n")

            elif "ECHO" == cmd_decode[0].upper():
                if len(cmd_decode) > 1:
                    value: str = cmd_decode[1]
                    k = str(DarkWizardEncodeDecode.wizard_encode([value]))
                    
                    s = f"${len(value)}\r\n{value}\r\n"
                    print(f"response : {k}")


                    client_socket.sendall(k.encode())
                else:
                    client_socket.sendall(b"-ERR wrong number of arguments for 'echo' command\r\n")       
            elif "SET" == cmd_decode[0]:
                 # set cmd has 2 arguments  key and value   ->  SET name1 thush
                 if len(cmd_decode) == 3:
                    status :str = db_cash.set_store(str(cmd_decode[0]), str(cmd_decode[2]))
                    if status == "OK":
                         client_socket.sendall(DarkWizardEncodeDecode.wizard_encode([status]))
                    else:
                        client_socket.sendall(b"-ERR unknown command\r\n")
                 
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
