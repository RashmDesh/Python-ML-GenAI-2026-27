# Q4. Write a program which accepts one number and prints that many numbers starting from 1.
# e.g no=5 o/p 1,2,3,4,5

def series(no):
    s=[]
    for i in range(1,no+1):
        s.append(i)

    return s

def main():
    value=int(input("Enter number :"))

    print(f"Number series  of {value} from 1 is {series(value)}")

if __name__=="__main__":
    main()