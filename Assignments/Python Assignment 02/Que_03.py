
# Q. What does the id() function return?
'''
Ans- The id() function in Python returns the "unique identity" of an object that  means memeory address. 

'''
a=10
b=10
print("Value of a:", a)
print("Type of a:", type(a))  # <class 'int'>
print("Memory address of a:", id(a)) #Gives memory address of a 140723026437680
print("\nValue of b:", b)
print("Type of b:", type(b))  # <class 'int'>
print("Memory address of b:", id(b)) #Gives memory address of b 140723026437680
# From above we say that address of a and b are same because python is using same memory location for integer.

a=[10]
b=[10]  
print("\nValue of a:", a)
print("Type of a:", type(a))  # <class 'list'>
print("Memory address of a:", id(a)) #Gives memory address of a list 2367708920960
print("\nValue of b:", b)
print("Type of b:", type(b))  # <class 'list'>
print("Memory address of b:", id(b)) #Gives memory address of b list 2367710478720
# From above we say that address of a and b are different because python is using different memory location for list.


# Q. Is the value retruned by id() same for two variables holding same values?
'''
Ans> yes,From baove code we say that for interger valriable a and b are holding same value 10 
the memory address of a and b are same because python is using same memory location for integer.
But for list a and list b are holding same value [10] but the memory address of list a and  list b
 are different because python is using different memory location for list.

'''