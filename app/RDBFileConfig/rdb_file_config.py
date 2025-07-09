from ..DarkWizardEncodeDecode import wizard_dir_encode
from typing import List, Dict

class RDBFileConfig():

    def __init__(self,args:List):
        self.list = args

    def handle_config(args:List[str], dir_path: str, db_file_name: str) -> bytes:
        if len(args) < 2:
            return b"-ERR wrong number of arg for CONFIG cmd\r\n"
        
        if args[0].upper() == "GET":
            if args[1].lower() == "dir":
                return wizard_dir_encode([args[1],dir_path])
            elif args[1].lower() == "dbfilename":
                return wizard_dir_encode(["dbfilename",db_file_name])