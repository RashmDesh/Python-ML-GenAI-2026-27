# Write a lambda function which accepts one number and returns True if divisible by 5.

DivisibalBy_5 = lambda no:(no%5==0)

 

def main():
    val=int(input('Enter first number:'))
   
    result=DivisibalBy_5(val)

    if result==True:
        print(f"{val} is Divisibal by 5")
    else:
         print(f"{val} is not Divisibal by 5")

if __name__=="__main__":
    main()