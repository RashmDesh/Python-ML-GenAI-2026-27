# Q3. Write a program which accepts one number and checks whether it is perfect number or not.
'''
Example: 6

Factors = 1, 2, 3

Sum = 1 + 2 + 3 = 6

Therefore, 6 is a Perfect Number.

'''
def perfect_number(num):

    sum = 0

    for i in range(1, num):

        if num % i == 0:
            sum = sum + i
    return sum

def main():
    value=int(input("Enter number to check it is perfect or not:"))

    result=perfect_number(value)

    if value==result:
        print(f"Given number {value} is perfect number")
    else:
        print(f"Given number {value} is not perfect number")

if __name__=="__main__":
    main()


