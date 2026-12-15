import Arithmatic as ar

def main():
    value1=int(input("Enter value1: "))
    value2=int(input("Enter value2: "))

    Ans=ar.Addition(value1,value2)
    print("Addition is :",Ans)

    
    Ans=ar.Substraction(value1,value2)
    print("substraction is :",Ans)

if __name__ =="__main__":
    main()
