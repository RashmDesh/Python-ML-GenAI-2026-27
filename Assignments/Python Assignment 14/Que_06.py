# Write a lambda function which accepts one number and returns True if number 
# is odd otherwise False.
CheckOdd = lambda no:(no%2!=0)

 

def main():
    val=int(input('Enter first number:'))
   
    result=CheckOdd(val)

    if result==True:
        print(f"{val} is odd")
    else:
         print(f"{val} is not odd")

if __name__=="__main__":
    main()