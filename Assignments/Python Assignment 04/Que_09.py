# Range data type in Python
# It is used to represent a sequence of numbers. 
# It is commonly used in loops and iterations to generate a series of numbers within a specified range.
#  The range data type is immutable, meaning that once it is created, its values cannot be changed.
def range_demo():
    # Creating a range object
    my_range = range(1, 10)  # Represents numbers from 1 to 9 (10 is exclusive)
    print("Range:", my_range)

    # Converting range to a list for display
    print("List of numbers in the range:", list(my_range))

    # Iterating through the range
    print("Iterating through the range:")
    for num in my_range:
        print(num, end=" ")

def range_demo_only_with_stop():
    # Creating a range object with only stop value
    my_range = range(5)  # Represents numbers from 0 to 4 (5 is exclusive)
    print("\nRange with only stop value:", my_range)

    # Converting range to a list for display
    print("List of numbers in the range:", list(my_range))


def main():
   # range_demo()
    range_demo_only_with_stop()


if __name__ == "__main__":
    main()