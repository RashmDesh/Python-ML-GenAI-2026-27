# Write a lambda function which accepts three numbers and returns largest number.

LargestNumber=lambda no1,no2 ,no3:no1 if(no1>no2 and no1>no3) else no2 if(no2>no3) else no3
        

def main():
    val1=int(input('Enter first number:'))
    val2=int(input("Enter secand number:"))
    val3=int(input("Enter Third number:"))

    result=LargestNumber(val1,val2,val3)

    
    print("Greater number is:",result)
    

if __name__=="__main__":
    main()