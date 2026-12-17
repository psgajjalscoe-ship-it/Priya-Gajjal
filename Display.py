import sys
x = int(input("Enter a number:"))

print("Data Type:",type(x))
print("Memory Type:",id(x))
print("size in bytes:",sys.getsizeof(x))