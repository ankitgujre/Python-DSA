# arr = [8,7,6,10,5,1,6]
arr = list(input("Enter Numbers: "))
minVal = arr[0]

for i in arr:
    if i < minVal:
        minVal = i
print('Lowest value: ',minVal)