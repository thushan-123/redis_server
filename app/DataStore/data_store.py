import threading


class DataStore():
    
    def __init__(self) -> None:
        self.key_map_store = {}
        self.lock = threading.Lock()

    def get_store(self,search_key) -> str:
        with self.lock:
            for key,value in self.key_map_store.items():
                if key == search_key:
                    return value
            return None

    def set_store(self, key, value) -> str:
        with self.lock:
            self.key_map_store[key] = value
            return "OK"
    

if __name__ == "__main__":

    db: DataStore = DataStore()

    print(db.set_store("name1","kamal"))

    print(db.get_store("name1"))
    