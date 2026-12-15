def Addition(no1,no2):
    Result=0
    Result=no1+no2
    return Result



def main():
    value1=int(input("Enter value1: "))
    value2=int(input("Enter value2: "))

    sum=Addition(value1,value2)

    print("Addition is :",sum)


if __name__ =="__main__":
    main()
