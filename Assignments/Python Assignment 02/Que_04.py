# Q. What is the purpose of getsizeof? Why memory size  different for different data types?

'''
The getsizeof() function returns the memory size (in bytes) occupiedd by an object in Python.
 It is used to determine the amount of memory that a particular object consumes. 
 The memory size can vary for different data types because different data types have different internal representations
and structures, which require varying amounts of memory to store their data.

'''

from sys import getsizeof

x=10
print("Size of x:", getsizeof(x)) #Gives memory size of x 28

y=3.14
print("Size of y:", getsizeof(y)) #Gives memory size of y 24

lst=[1,2,3]
print("Size of lst:", getsizeof(lst)) #Gives memory size of lst 88

#  Why memory size  different for different data types?
'''
Different data types required different amount of memory to store their data.
Each data tpye has different internla sturture and different storage requirement.
e.g.
integer - number(10)-28 bytes
float - decimal(3.14)-24 bytes
list - collection of values-[1,2,3]-88 bytes

all above data types store differnt values and have different internal structure so they require different amount of memory to store their data.
therefore meory consumption varies depending on the data types.


data tyoes --- internal structure --- memory allocation ---memory size
integer --- number --- 28 bytes
float --- decimal --- 24 bytes
list --- collection --- 88 bytes    
'''
