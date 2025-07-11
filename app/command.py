
import time
from typing import Optional, Dict, List
import socket

from .DarkWizardEncodeDecode import wizard_encode, wizard_dir_encode, wizard_decode
from .DataStore import DataStore

BUFFER_SIZE = 1024

class PingCmd:

    def __init__(self, arg: List = None):
        self.arg: list = arg

        
    def ping(self) -> bytes:
        return b"+PONG\r\n"
    


class EchoCmd:
    def __init__(self,lst: list):
        self.lst = lst

    def echo(self) -> bytes:
        if len(self.lst) > 1:
            value: str = self.lst[1]
                    
            res: bytes = wizard_encode([value])
            # s = f"${len(value)}\r\n{value}\r\n"

            #print(f"response : {res}")
            return res
        else:
            return b"-ERR wrong number of arguments for 'echo' command\r\n"
        


class SetGetCmd:
        
        # db_cash: DataStore = DataStore()

        def __init__(self,lst: list, db_cash:DataStore):
            self.lst = lst
            self.db_cash = db_cash
               
        
        def set(self) -> bytes:
                # set cmd has 2 arguments  key and value   ->  SET name1 thush
            if len(self.lst) == 3:
                status :str = self.db_cash.set_store(str(self.lst[1]), str(self.lst[2]))

                if status == "OK":
                         return b"+OK\r\n"
                else:
                     return b"-ERR failed to set key\r\n"
                
                
            elif len(self.lst) == 5:
                if "PX" ==self.lst[3].upper():
                    try:
                        current_time = time.time() * 1000    # conver to mili seconds
                        exp_time = current_time + float(self.lst[4])
                        status: str = self.db_cash.set_store(str(self.lst[1]),str(self.lst[2]),exp=exp_time)
                        if status == "OK":
                            return b"+OK\r\n"
                        else:
                             return b"-ERR failed to set key\r\n"
                    except Exception as e:
                            
                            return b"-ERR PX value is not an integer\r\n"

            else:
                return b"-ERR unknown command\r\n"
            
        def get(self) -> bytes:
            if len(self.lst) == 2:
                data = self.db_cash.get_store(str(self.lst[1]))
                print("data", data)
                if data is not None:
                    return wizard_encode([data])
                else:
                    return b"$-1\r\n"
            elif len(self.lst) == 1:
                return b"$-1\r\n"
            

class KeyCmd: 

    def __init__(self,data_store:DataStore):
         self.data_store = data_store

    def get_key(self,key_expression:str) -> bytes:
         
        try:
            lst: list = self.data_store.search_key(key_expression)
            if len(lst) > 0:
                return wizard_dir_encode(lst)
            else:
                return b"$-1\r\n"
        except Exception as e:
            return b"-ERR invalid pattern\r\n"

    