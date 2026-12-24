# Write a lambda function which accepts two numbers and returns addition.

Addition=lambda no1,no2: no1+no2

    
def main():
    val1=int(input('Enter 1st number:'))
    val2=int(input('Enter 2nd number:'))
    
    result=Addition(val1,val2)
    print(f"CAddition of number {val1} & {val2} is:",result)

if __name__=="__main__":
    main()
