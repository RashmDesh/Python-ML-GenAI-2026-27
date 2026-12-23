# Write a program which accepts one number and prints all odd numbers till that number.

def AllOddNumber(no):
    odd_num=list()
    for i in range(1,no+1):
        if (i%2!=0):
            odd_num.append(i)
            print(i)

    return odd_num

        
    
def main():
    val=int(input("Enter number :"))
    result=AllOddNumber(val)

    print(f"All odd number upto {val} are:",result)


if __name__ =="__main__":
    main()