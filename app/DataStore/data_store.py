

class DataStore():
    
    def __init__(self) -> None:
        self.key_map_store = {}


    def get_store(self,search_key) -> str:
        for key,value in self.key_map_store.items():
            if key == search_key:
                return value
        return None

    def put_store(self, key, value) -> str:
        self.key_map_store[key] = value
        return "OK"
    

if __name__ == "__main__":

    db: DataStore = DataStore()

    print(db.put_store("name","kamal"))

    print(db.get_store("name1"))
    