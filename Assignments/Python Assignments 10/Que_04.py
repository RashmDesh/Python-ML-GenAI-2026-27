# Write a program which accepts one number and prints all even numbers till that number.

def AllEvenNumber(no):
    even_num=list()
    for i in range(1,no+1):
        if (i%2==0):
            even_num.append(i)
           # print(i)

    return even_num

        
    


def main():
    val=int(input("Enter number :"))
    result=AllEvenNumber(val)

    print(f"All even number upto {val} are:",result)


if __name__ =="__main__":
    main()