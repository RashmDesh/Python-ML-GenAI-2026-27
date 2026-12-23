# Q4. Write a program which accepts one number and prints reverse of that number.

def ReverseOfNumber(no):
    rev=0
    orignal_no=no
    while(no !=0):
        digit= no%10
        rev=digit+rev*10
        no=no//10
    
    return rev
    

def main():

  val=int(input("Enter number to find revrese of number:"))

  result=ReverseOfNumber(val)
  print(f"Reverse of number {val} is:",result)

 

if __name__=="__main__":
   main()