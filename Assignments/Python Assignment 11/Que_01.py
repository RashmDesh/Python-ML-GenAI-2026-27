# Q1. Write a program which accepts one number and checks whether it is prime or not.
def prime_number(num):
    prime_list=[]

    if num <=1:
        print("Not Prime")
        
    else:
        prime_list.append(1)
        for i in range(2,num+1):
            if(num % i)==0:
                prime_list.append(i)


    if len(prime_list)==2:
        print(f"Number {num} is prime ,it is divided by:",prime_list)
    else:
        print(f"Number {num} is Not prime it is divided by:",prime_list)
    print(prime_list)


    pass

def main():
    val=int(input("Enter number:"))
    prime_number(val)
    pass

if __name__=="__main__":
    main()






