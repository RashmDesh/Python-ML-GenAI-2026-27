''' 
Write program to displays:
- value
- Type
- Memory address 

for a variable using appropriate built-in function
  
'''

Number = 10
Name="Rashmi"

print("Value of Number:", Number)
print("Type of Number:", type(Number))  # <class 'int'>
print("Memory address of Number:", id(Number)) #Gives memory address of Number

print("\nValue of Name:", Name)     
print("Type of Name:", type(Name)) # <class 'str'>
print("Memory address of Name:", id(Name)) #Gives memory address of Name