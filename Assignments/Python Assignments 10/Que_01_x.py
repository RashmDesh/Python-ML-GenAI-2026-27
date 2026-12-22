# Write a program which accepts one number and prints multiplication table of that number.

def multiplication_table(no): 
    table=[]
    multi=0

    for i in range(1,11):
        multi=no*i 
        table.append(multi)

    return table
    

def main():
    val=int(input("Enter number :"))
    result= multiplication_table(val)
    print(f"Multiplication table of {val} is:")
    print(result)


if __name__ =="__main__":
    main()