# fucntion names Displau( that prints"Jai Ganesh " on console
def Display():
    print("Jai Ganesh")

 # fucntion ChkGreater() that acdept two numbe and print greater number
def ChkGreater(no1,no2):
    if no1>no2:
        return True 
    else:
        return False

#function which accepts one number and prints square of that number.  Input: 5  Output: 25

def SquareOfNumber(no):
    return no*no

# function which accepts one number and prints cube of that number.

def CubeOfNumber(no):
    return no*no*no

# function which accepts one number and checks whether it is divisible by 3 and 5.
#Input: 15      Output: Divisible by 3 and 5

def Check_Divisility(no):
    if((no%3==0) and (no %5==0)):
        return True
    else:
        return False

