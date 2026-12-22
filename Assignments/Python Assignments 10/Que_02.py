# Write a program which accepts one number and prints sum of first N natural numbers.

'''
def SumOfNaturalNumber(no):
    sum=0
    for i in range(1,no+1):
        sum=sum+i 
        print(sum)
       
    return sum

'''
    
SumOfNaturalNumber= lambda no : sum([ i for i in range(1,no+1)])

def main():
    val=int(input("Enter number :"))
    result=SumOfNaturalNumber(val)
    print(f"Sume of first {val }natural number is:",result)


if __name__ =="__main__":
    main()