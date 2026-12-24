# Write a lambda function which accepts one number and returns square of that number.

SquareOfNumber=lambda no : no*no

    
def main():
    val1=int(input('Enter number:'))
   
    result=SquareOfNumber(val1)
    print(f"Square if number {val1} is:",result)

if __name__=="__main__":
    main()
