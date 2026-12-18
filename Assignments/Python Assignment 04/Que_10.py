# Range data type in Python

def range_start_stop():
    # Creating a range object with start and stop values
    my_range = range(1, 10)  # Represents numbers from 1 to 9 (10 is exclusive)
    print("Range with start and stop:", my_range)

    # Converting range to a list for display
    print("List of numbers in the range:", list(my_range))

    # Iterating through the range
    print("Iterating through the range:")
    for num in my_range:
        print(num, end=" ")


def range_start_stop_step():
    # Creating a range object with start, stop, and step values
    my_range = range(1, 10, 2)  # Represents numbers from 1 to 9 with a step of 2
    print("Range with start, stop, and step:", my_range)

    # Converting range to a list for display
    print("List of numbers in the range:", list(my_range))

    # Iterating through the range
    print("Iterating through the range:")
    for num in my_range:
        print(num, end=" ")


def main():
    range_start_stop()
    print()  # For better readability
    range_start_stop_step()

if __name__=="__main__":
    main()