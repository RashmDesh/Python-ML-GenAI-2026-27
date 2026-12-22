# Write a program which accepts one number and prints factorial of that number.

def FactorialOfNumber(no):
    multi=1

    for i in range(1,no+1):
        multi=multi*i
        #print(multi)

    return multi


FactorialOfNumber = lambda no : ([i for i in range(1,no+1)])



def main():
    val=int(input("Enter number :"))
    result=FactorialOfNumber(val)

    print(f"Factoril of {val} is:",result)


if __name__ =="__main__":
    main()