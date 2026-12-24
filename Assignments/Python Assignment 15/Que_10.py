# Write a lambda function using filter() which accepts a list of numbers and 
# returns the count of even numbers.

def Even(no):
    return no%2==0

def main():
    val=int(input("Enter how many number you want to accept:"))
    ip_value=[]

    for i in range(val):
        no=int(input("Enter numbers:"))
        ip_value.append(no)

    print(ip_value)

    result=list(filter(Even,ip_value))
    print("Even list:",result)
    print(f"Count of Even number in List:",len(result))

if __name__=="__main__":
    main()