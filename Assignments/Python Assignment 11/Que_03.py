# Q3. Write a program which accepts one number and prints sum of digits.
def SumOfDigit(no):
    sum=0
    while(no !=0):
        digit= no%10
        sum = sum+digit
    #   print(sum)
        no = no // 10

    return sum
    

def main():

  val=int(input("Enter number to find sum of digitr:"))

  result=SumOfDigit(val)
  print(f"Sum of digit for number {val} is:",result)

 

if __name__=="__main__":
   main()