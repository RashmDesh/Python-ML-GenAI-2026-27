# Write a program which accepts one number and prints multiplication table of that number.

def multiplication_table(no):
    print(f"Multiplication table of {no} is:")
    for i in range(1,11):
        print(no*i)
    


def main():
    val=int(input("Enter number :"))
    multiplication_table(val)


if __name__ =="__main__":
    main()