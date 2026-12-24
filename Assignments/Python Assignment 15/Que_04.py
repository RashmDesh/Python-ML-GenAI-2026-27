# Write a lambda function using reduce() which accepts a list of numbers and
#  returns the addition of all elements.
from functools import reduce 

def addition(no1,no2):
    return no1+no2

def main():

    val=int(input("Enter how many number you want to accept:"))
    ip_value=[]
    
    for i in range(val):
        no=int(input("Enter numbers:"))
        ip_value.append(no)
    
    print(ip_value)
    
    result=reduce(addition,ip_value)
    print("Addition of  all elemet in list:",result)

if __name__=="__main__":
    main()