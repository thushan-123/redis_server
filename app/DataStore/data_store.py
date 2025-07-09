import threading
import time

class DataStore():
    
    def __init__(self) -> None:
        self.key_map_store = {}
        self.lock = threading.Lock()

    def get_store(self,search_key) -> str:
        with self.lock:
            for key,data in self.key_map_store.items():
                if (key == search_key and data['exp'] is not None):
                    if (key == search_key and data['exp'] > (time.time()*1000)):
                        return data['value']
                    else:
                        del self.key_map_store[key]
                        break
                elif key == search_key and data['exp'] is None:
                    return data['value']
            return None

    def set_store(self, key, value, exp=None) -> str:
        with self.lock:
            self.key_map_store[key] = {'value': value, 'exp': exp}
            return "OK"
    

if __name__ == "__main__":

    db: DataStore = DataStore()

    print(db.set_store("name1","kamal",exp=time.time() *1000 + 10000))

    time.sleep(3)

    print(db.get_store("name1"))
    