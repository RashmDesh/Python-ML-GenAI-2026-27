'''
a=10
b=10

and 

a=[10]
b=[10]

expalin using Id() function
'''
a=10
b=10
print("Value of a:", a)
print("Type of a:", type(a))  # <class 'int'>
print("Memory address of a:", id(a)) #Gives memory address of a 140723026437680
print("\nValue of b:", b)
print("Type of b:", type(b))  # <class 'int'>
print("Memory address of b:", id(b)) #Gives memory address of b 140723026437680

a=[10]
b=[10]  
print("\nValue of a:", a)
print("Type of a:", type(a))  # <class 'list'>
print("Memory address of a:", id(a)) #Gives memory address of a list 2367708920960
print("\nValue of b:", b)
print("Type of b:", type(b))  # <class 'list'>
print("Memory address of b:", id(b)) #Gives memory address of b list 2367710478720

'''
See the output of  memory address of a and b (value mentiones in comment) are same for integer and different for list.
That means python is using same memory location for integer and different memory location for list.
mahnaje variable madhe kay value aahe tyala memory address assign kela jato.
10 value is refer to same memory location for both a and b. 
but list is mutable so python assign different memory location for a and b.
'''