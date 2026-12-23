# Q3. Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.

def Addition(num1,num2):
    return num1+num2

def substraction(num1,num2):
    if num1>num2:
        return num1-num2
    else:
        return num2-num1

def multiplication(num1,num2):
    return num1*num2

def division(num1,num2):
    return num1/num2


def main():
    number_1=int(input("Enter fisrt number"))
    number_2=int(input("Enter secand number"))

    print(f"Addition of {number_1} and {number_2} is {Addition(number_1,number_2)}")
    print(f"Sunstraction of {number_1} and {number_2} is {substraction(number_1,number_2)}")
    print(f"Multiplication of {number_1} and {number_2} is {multiplication(number_1,number_2)}")
    print(f"Division of {number_1} and {number_2} is {division(number_1,number_2)}")



if __name__=="__main__":
    main()