#   [b'*2', b'$4', b'ECHO', b'$3', b'hey'] byte array convert string array   -> ['*2', '$4', 'ECHO', '$3', 'hey']

#   ["ECHO","hey"]  *2\r\n$4\r\nECHO\r\n$3\r\nhey\r\n

def wizard_encode (arr_data: list) -> bytes:
    
    # check size of length
    arr_data_size: int = len(arr_data)

    encoded_str: str = f"*{arr_data_size}\r\n"

    # $4\r\nECHO\r\n
    for x in arr_data:
        l: int = len(x)
        encoded_str += f"${l}\r\n{x}\r\n"

    return encoded_str.encode()


if __name__ == "__main__":
    print(wizard_encode(["ECHO","hey"]))

    if b"*2\r\n$4\r\nECHO\r\n$3\r\nhey\r\n" == wizard_encode(["ECHO","hey"]):
        print("ok")









