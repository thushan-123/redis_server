
import time
from typing import Optional, Dict, List
import socket

from .DarkWizardEncodeDecode.encode import wizard_encode

BUFFER_SIZE = 1024

class PingCmd:

    def __init__(self, arg: List = None):
        self.arg: list = arg

        
    def ping(self) -> bytes:
        return b"+PONG\r\n"
    


class EchoCmd:
    def __init__(self, lst:list):
        self.list = list

    def echo(self) -> bytes:
        if len(self.list) > 1:
            value: str = self.list[1]
                    
            res: bytes = wizard_encode([value])
                    # s = f"${len(value)}\r\n{value}\r\n"

            print(f"response : {res}")


            client_socket.sendall(res)
        else:
            client_socket.sendall(b"-ERR wrong number of arguments for 'echo' command\r\n")