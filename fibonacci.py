import sys

a = 0
b= 1

n = int(input("Enter number: "))

for i in range(n):
    new = a+b
    print(new, end=" ")
    
    b = a
    a = new
    
    
# print(sys.getsizeof(a))