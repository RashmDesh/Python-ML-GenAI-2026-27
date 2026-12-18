# difference between bytes and  bytearray

def bytes_demo():
    b= bytes([65,66,67])
    print("Byte :",b)
    print(type(b))
    b[0]=97   # error as bytes are immutable and bytearray works beacuse bytearray is mutable
    print("Modified bytes:",b)
    

def bytearray_demo():
    ba=bytearray([65,66,67])
    print("bytearray is:",ba)
    print(type(ba))
    ba[0]=97    #bytearray works beacuse bytearray is mutable
    print("modified bytearray:\n",ba)

def main():
    
    bytearray_demo()
    bytes_demo()

if __name__=="__main__":
    main()