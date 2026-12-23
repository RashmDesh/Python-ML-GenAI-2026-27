# Write a program which accepts one number and prints factorial of that number.
from math import prod


FactorialOfNumber = lambda no : prod([i for i in range(1,no+1)])



def main():
    val=int(input("Enter number :"))
    result=FactorialOfNumber(val)

    print(f"Factoril of {val} is:",result)


if __name__ =="__main__":
    main()