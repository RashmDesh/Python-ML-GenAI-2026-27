# Q5. Write a program which accepts one number and prints that many numbers in reverse order.

def series(no):
    s=[]
    for i in range(1,no+1):
        s.append(i)

    return s

def main():
    value=int(input("Enter number :"))

    result=series(value)

    print(f"Number series  of {value} from 1 is {result} and revserse is {result[::-1]}")

if __name__=="__main__":
    main()