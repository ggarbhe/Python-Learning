# Data Type
x = 10     
print(type(x))

y = 3.14
print(type(y))

name = "Python"
print(type(name))

# Memory Address
x = (4,5,6)
print(id(x))

y = (8,9,0)
print(id(y))

#Size in Bytes
import sys
var = input("Enter a value:")
print("size in bytes:",sys.getsizeof(var))
