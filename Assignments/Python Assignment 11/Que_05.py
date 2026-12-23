# Q5. Write a program which accepts one number and checks whether it is palindrome or not.

def ReverseOfNumber(no):
    rev=0
    orignal_no=no
    while(no !=0):
        digit= no%10
        rev=digit+rev*10
        no=no//10
    
    return rev
    

def main():

  val=int(input("Enter number to find revrese of number and check pallindrome:"))

  result=ReverseOfNumber(val)
  print(f"Reverse of number {val} is:",result)

  if(result==val):
    print(f"Number {val} is pallindrome")
  else:
    print(f"Number {val} is not pallindrome")
    

 

if __name__=="__main__":
   main()
