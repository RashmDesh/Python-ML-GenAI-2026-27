# Write a program to take users name and age and display
# Hello <name>,you will turn <age+1> next year

name=input("Enter your name: ")
age=int(input("Enter your age: "))  # Convert the input string to an integer using int() function
print(f"Hello {name}, you will turn {age + 1} next year.")