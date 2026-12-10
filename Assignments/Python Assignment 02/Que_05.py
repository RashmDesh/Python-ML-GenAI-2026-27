'''
predict output and explain why this happen
'''

a=10
b=10
print(id(a)==id(b)) # True

'''
The output of the code will be `True`.
When you assign the value `10` to both `a` and `b`, Python does not create two separate integer objects; 
instead, it points both `a` and `b` to the same memory location where the integer `10` is stored
'''