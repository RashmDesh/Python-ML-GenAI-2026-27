# Write a lambda function which accepts two numbers and returns minimum number.

MinNumber=lambda no1,no2 : no1<no2
        

def main():
    val1=int(input('Enter first number:'))
    val2=int(input("Enter secand number:"))

    result=MinNumber(val1,val2)

    if result==True:
        print("Minimum number is:",val1)
    else:
        print("Minimum number is:",val2)

if __name__=="__main__":
    main()