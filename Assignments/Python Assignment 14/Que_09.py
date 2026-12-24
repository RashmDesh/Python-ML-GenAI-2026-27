# Write a lambda function which accepts two numbers and returns multiplication.

multi=lambda no1,no2: no1*no2

    
def main():
    val1=int(input('Enter 1st number:'))
    val2=int(input('Enter 2nd number:'))
    
    result=multi(val1,val2)
    print(f"Multiplication of number {val1} & {val2} is:",result)

if __name__=="__main__":
    main()
