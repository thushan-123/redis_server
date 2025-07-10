import socket
import threading
import sys
import signal
import time
import argparse
from typing import Dict,List,Optional


from .DarkWizardEncodeDecode import wizard_decode,wizard_encode,wizard_dir_encode
from .DataStore import DataStore
from .command import PingCmd, EchoCmd
from .RDBFileConfig import RDBFileConfig

BUFFER_SIZE = 1024

FILE_PATH = "/tmp/redis-files"
DUMP_DB = "dump.rdb"

def signal_to_terminate(sig ,frame):
    #print(f"Terminate the program {sig}")
    sys.exit(0)


# SIGINT  -> ctrl + c

signal.signal(signal.SIGINT,signal_to_terminate)    # attach to signal

# create the datasource object
db_cash: DataStore = DataStore()


# The SET command is used to set a key to a value. The GET command is used to retrieve the value of a key

def concurrent_users(client_socket:socket.socket):

    try:
        
        while True:

            recived_cmd = client_socket.recv(BUFFER_SIZE)

            # client set if not data  close to the client connection
            if not recived_cmd:
                break

            print(f"client send command : {wizard_decode(recived_cmd)}")

            cmd_decode: list = wizard_decode(recived_cmd)

            # handle client ping commnd   b"*1\r\n$4\r\nPING\r\n"
            if "PING" == cmd_decode[0].upper():

                pingCmd: PingCmd = PingCmd()
                client_socket.sendall(pingCmd.ping())
                

            elif "ECHO" == cmd_decode[0].upper():
                echoCmd: EchoCmd = EchoCmd(cmd_decode)
                client_socket.sendall(echoCmd.echo())
                # if len(cmd_decode) > 1:
                #     value: str = cmd_decode[1]
                    
                #     res: bytes = wizard_encode([value])
                #     # s = f"${len(value)}\r\n{value}\r\n"

                #     print(f"response : {res}")


                #     client_socket.sendall(res)
                # else:
                #     client_socket.sendall(b"-ERR wrong number of arguments for 'echo' command\r\n")     

            elif "SET" == cmd_decode[0].upper():
                 
                # set cmd has 2 arguments  key and value   ->  SET name1 thush
                if len(cmd_decode) == 3:
                    status :str = db_cash.set_store(str(cmd_decode[1]), str(cmd_decode[2]))

                    if status == "OK":
                         client_socket.sendall(b"+OK\r\n")
                elif len(cmd_decode) == 5:
                    if "PX" == cmd_decode[3].upper():
                        try:
                            current_time = time.time() * 1000    # conver to mili seconds
                            exp_time = current_time + float(cmd_decode[4])
                            status: str = db_cash.set_store(str(cmd_decode[1]),str(cmd_decode[2]),exp=exp_time)
                            if status == "OK":
                                client_socket.sendall(b"+OK\r\n")
                        except Exception as e:
                            print("SET cmd PX error : " + e)
                            client_socket.sendall(b"-ERR PX value is not an integer\r\n")

                else:
                    client_socket.sendall(b"-ERR unknown command\r\n")

            elif "GET" == cmd_decode[0].upper():
                if len(cmd_decode) == 2:
                    data = db_cash.get_store(str(cmd_decode[1]))
                    print("data", data)
                    if data is not None:
                        client_socket.sendall(wizard_encode([data]))
                    else:
                        client_socket.sendall(b"$-1\r\n")
                elif len(cmd_decode) == 1:
                    client_socket.sendall(b"$-1\r\n")
            elif "CONFIG" == cmd_decode[0].upper():
                rdb_file_config: RDBFileConfig = RDBFileConfig([cmd_decode[1],cmd_decode[2]])
                re = rdb_file_config.handle_config(FILE_PATH,DUMP_DB)
                client_socket.sendall(re)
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



pass_arg =argparse.ArgumentParser(description= "Snich Server")
pass_arg.add_argument("--dir", type=str, default=FILE_PATH, help="Directory to store the rdb file")
pass_arg.add_argument("--dbfilename", type=str, default=DUMP_DB, help="Name of the rdb file")

if __name__ == "__main__":
    args = pass_arg.parse_args()
    FILE_PATH = args.dir
    DUMP_DB = args.dbfilename
    main()
