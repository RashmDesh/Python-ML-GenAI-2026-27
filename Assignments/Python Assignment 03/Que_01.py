# Write a fucntion to accept two numbers and return their multiplication

def multiply_numbers(num1, num2):
    return num1 * num2  

def main():
    value1 = int(input("Enter the first number: "))
    value2 = int(input("Enter the second number: "))
    result = multiply_numbers(value1, value2)
    print("The multiplication of", value1, "and", value2, "is:", result)

if __name__ == "__main__":
    main()