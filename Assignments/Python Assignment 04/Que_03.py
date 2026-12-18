# Python program to demonstrate the difference between list and tuple

def main():
    lst=[10,20,30]
    tpl=(10,20,30)
    print("List:", lst)
    print("Tuple:", tpl)

    lst[0]=100
    print("Modified List:", lst)

    tpl[0]=100
    print("Modified Tuple:", tpl)  # TUPLE IS IMMUTABLE SO IT WILL RAISE AN ERROR

if __name__ == "__main__":
    main()