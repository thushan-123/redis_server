from ..DarkWizardEncodeDecode import wizard_dir_encode
from typing import List, Dict

class RDBFileConfig():

    def __init__(self,args:List):
        self.list = args

    def handle_config(self ,dir_path: str, db_file_name: str) -> bytes:
        if len(self.list) < 2:
            return b"-ERR wrong number of arg for CONFIG cmd\r\n"
        
        if self.list[0].upper() == "GET":
            if self.list[1].lower() == "dir":
                return wizard_dir_encode([self.list[1],dir_path])
            elif self.list[1].lower() == "dbfilename":
                return wizard_dir_encode(["dbfilename",db_file_name])
        else:
            return b"-ERR for CONFIG cmd\r\n"



# if __name__ == "__main__":
#     rdb_file_config: RDBFileConfig = RDBFileConfig(["GET", "dir"])
#     print(rdb_file_config.handle_config("app/RDBFileConfig", "dump.rdb"))
    
#     rdb_file_config = RDBFileConfig(["GET", "dbfilename"])
#     print(rdb_file_config.handle_config("app/RDBFileConfig", "dump.rdb"))
    
    