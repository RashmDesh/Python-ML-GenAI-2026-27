# Q2. Write a program which accepts one number and prints count of digits in that number.

def CountOfDigitUsingString(no):
 return len(str(no))

def CountOfDigit(no):
    count= 0

    while(no !=0):
        no=no // 10
        count= count+1

    return count

def main():

  val=int(input("Enter number to check how many digits in this number:"))

  result=CountOfDigitUsingString(val)
  print(f"Count of digit for number {val} is:",result)

  result=CountOfDigit(val)
  print(f"Count of digit for number {val} is:",result)


if __name__=="__main__":
   main()
