# Write a program to display datatype ,memory address and size in bytes of a variable entered by user.
import sys


def main():
    user_input = input("Enter a variable: ")
    variable_type = type(user_input)
    memory_address = id(user_input)
    size_in_bytes = sys.getsizeof(user_input)

    print("Data type of the variable:", variable_type)   # string
    print("Memory address of the variable:", memory_address) # memory address
    print("Size of the variable in bytes:", size_in_bytes) # size in bytes

if __name__ == "__main__":
    main()


