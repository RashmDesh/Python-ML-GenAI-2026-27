# Write a lambda function using reduce() which accepts a list of numbers and 
# returns the product of all elements.
from functools import reduce

def product(no1,no2):
    return no1*no2
    

def main():
    val=int(input("Enter how many number you want to accept:"))
    ip_value=[]

    for i in range(val):
        no=int(input("Enter numbers:"))
        ip_value.append(no)

    print(ip_value)

    result=reduce(product,ip_value)
    print("Product of all list:",result)

if __name__=="__main__":
    main()