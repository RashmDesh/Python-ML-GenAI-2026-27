# Difference between print and return statement in python

def Addition(No1,No2):
    print("Addition of two numbers is:",No1+No2)
    return No1+No2

def main():
    value1 = int(input("Enter the first number: "))
    value2 = int(input("Enter the second number: "))
    Addition(value1,value2)
    result = Addition(value1,value2)
    print("The addition of",value1,"and",value2,"is:",result)
    
if __name__=="__main__":
    main()


    #   print() show output on colsole 
    # but return statement return the value to the calling function and it can be stored in a variable for further use.