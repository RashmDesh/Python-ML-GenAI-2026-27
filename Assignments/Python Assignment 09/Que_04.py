# Write a program which accepts one number and prints cube of that number.

def CubeOfNumber(no):
    return no*no*no
    
def main():
    val1=int(input('Enter number:'))
   
    result=CubeOfNumber(val1)
    print(f"cUbe of number {val1} is:",result)

if __name__=="__main__":
    main()
