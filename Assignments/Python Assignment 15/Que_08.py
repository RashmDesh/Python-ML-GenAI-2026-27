# Write a lambda function using filter() which accepts a list of numbers and 
# returns a list of numbers divisible by both 3 and 5.

def Divisibal_by(no):
    if((no%3==0)and(no%5==0)):
        return no

def main():
    val=int(input("Enter how many number you want to accept:"))
    ip_value=[]

    for i in range(val):
        no=int(input("Enter numbers:"))
        ip_value.append(no)

    print(ip_value)

    result=list(filter(Divisibal_by,ip_value))
    print(f"Divisibal by 3 and 5 List:",result)

if __name__=="__main__":
    main()