# Write a lambda function using reduce() which accepts a list of numbers and 
# returns the maximum element.
from functools import reduce

def max(no1,no2):
    if(no1>no2):
        return no1
    else:
        return no2

def main():
    val=int(input("Enter how many number you want to accept:"))
    ip_value=[]

    for i in range(val):
        no=int(input("Enter numbers:"))
        ip_value.append(no)

    print(ip_value)

    result=reduce(max,ip_value)
    print(f"Maximum number is:",result)

if __name__=="__main__":
    main()