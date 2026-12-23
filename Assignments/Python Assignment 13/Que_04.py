# Q4. Write a program which accepts one number and prints binary equivalent.
def BinaryEqu(num):
    dig=""
    rem=0

    while(num>0):
        rem=num%2
        dig=str(rem)+dig
        num=num //2

    return dig 




def main():
    no=int(input("Enter number to convert into binary equivalent"))

    result=BinaryEqu(no)
    print(f"Binary  is:",result)


if __name__=="__main__":
    main()

