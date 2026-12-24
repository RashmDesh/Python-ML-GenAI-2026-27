# Write a lambda function using map() which accepts a list of numbers and 
# returns a list of squares of each number.
def square(no):
    return  no*no

def main():
    val=int(input("Enter how many number you want to accept:"))
    ip_value=[]

    for i in range(val):
        no=int(input("Enter numbers:"))
        ip_value.append(no)

    print(ip_value)

    result=list(map(square,ip_value))
    print(f"Square List:",result)

if __name__=="__main__":
    main()