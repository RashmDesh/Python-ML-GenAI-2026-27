# Write a program which accepts one number and prints multiplication table of that number.

multiplication_table=lambda no : [no * i for i in range(1,11)]
    

def main():
    val=int(input("Enter number :"))
    result= multiplication_table(val)
    print(f"Multiplication table of {val} is:")
    print(result)


if __name__ =="__main__":
    main()