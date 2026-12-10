'''
Why does the input() function return a string?
How can you convert it to another data type?
'''
number=input("Enter a number: ")  # input() function returns a string by default
print("The input is of type:", type(number))  # Display the type of the input
# from avove we say that input() function returns a string because it takes the input from user as a string by default

# also python treats keyboard input as a string, so even if the user enters a number, it will be stored as a string.
# keyboard madhun aaleli pratek inpute value python string mahnun accept karto.

# Convert the string to an integer
number = int(number)
print("The input is now of type:", type(number))  # typecasting the string to integer using int() function

