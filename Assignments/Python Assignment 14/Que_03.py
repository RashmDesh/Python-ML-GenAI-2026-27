# Write a lambda function which accepts two numbers and returns maximum number.

MaxNumber=lambda no1,no2 : no1>no2
        

def main():
    val1=int(input('Enter first number:'))
    val2=int(input("Enter secand number:"))

    result=MaxNumber(val1,val2)

    if result==True:
        print("Greater number is:",val1)
    else:
        print("Greater number is:",val2)

if __name__=="__main__":
    main()