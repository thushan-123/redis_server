

class DataStore():
    
    def __init__(self) -> None:
        self.key_map_store = {}


    def get_store(self,search_key):
        for key,value in self.key_map_store.items:
            if key == search_key:
                return value
        return None

    def put_store(self, key, value):
        self.key_map_store[key] = value
        return "OK"