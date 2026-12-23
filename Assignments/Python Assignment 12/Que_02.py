# Q2. Write a program which accepts one number and prints its factors.

def factors(num):
    factors_list=[]

    for i in range(1,num+1):
        if(num % i)==0:
            factors_list.append(i)

    return factors_list

def main():
    ip_num=int(input("Enter number to find its factor:"))

    result=factors(ip_num)

    print(f"Factors of {ip_num} is :",result)

if __name__=="__main__":
    main()