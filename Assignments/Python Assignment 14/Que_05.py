# Write a lambda function which accepts one number and returns True if number is even otherwise False.
# Write a lambda function which accepts two numbers and returns minimum number.

CheckEven = lambda no:(no%2==0)

 

def main():
    val=int(input('Enter first number:'))
   
    result=CheckEven(val)

    if result==True:
        print(f"{val} is even")
    else:
         print(f"{val} is not even")

if __name__=="__main__":
    main()