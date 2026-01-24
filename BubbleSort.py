unsortarr = list(map(int, input("Enter numbers: ").split()))

n = len(unsortarr)
print("size =", n)

for i in range(n-1):
    for j in range(n-i-1):
        if unsortarr[j] > unsortarr[j+1]:
            unsortarr[j], unsortarr[j+1] = unsortarr[j+1], unsortarr[j]

print("Sorted array:", unsortarr)
