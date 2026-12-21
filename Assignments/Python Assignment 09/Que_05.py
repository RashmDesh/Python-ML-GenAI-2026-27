# Write a program which accepts one number and checks whether it is divisible by 3 and 5.
#Input: 15      Output: Divisible by 3 and 5

def Check_Divisility(no):
    if((no%3==0) and (no %5==0)):
        return True
    else:
        return False

def main():
    val1=int(input('Enter number:'))
   
    result=Check_Divisility(val1)

    if result==True:
        print(f"Number {val1} is divisible by 3 and 5")
    else:
        print(f"Number {val1} is not divisible by 3 and 5")

if __name__=="__main__":
    main()
