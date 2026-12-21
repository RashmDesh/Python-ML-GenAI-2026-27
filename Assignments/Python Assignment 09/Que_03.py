#  Write a program which accepts one number and prints square of that number.  Input: 5  Output: 25

def SquareOfNumber(no):
    return no*no

    
def main():
    val1=int(input('Enter number:'))
   
    result=SquareOfNumber(val1)
    print(f"Square if number {val1} is:",result)

if __name__=="__main__":
    main()
