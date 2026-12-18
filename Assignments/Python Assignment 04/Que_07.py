# predict the output of the following code snippet

def main():
    d={ 1:"one",1:"ONE", 2:"two"}
    print(d) # output: {1: 'ONE', 2: 'two'} 
    # this happens because dictionary keys must be unique, 
    # and when a duplicate key is encountered, the last value assigned to that key will overwrite the previous value.


if __name__ == "__main__":
    main()

