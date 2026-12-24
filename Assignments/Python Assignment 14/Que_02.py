# Write a lambda function which accepts one number and returns cube of that number.

CubeOfNumber=lambda no : no*no*no

    
def main():
    val1=int(input('Enter number:'))
   
    result=CubeOfNumber(val1)
    print(f"Cube of number {val1} is:",result)

if __name__=="__main__":
    main()
