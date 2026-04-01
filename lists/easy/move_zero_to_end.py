arr = [0,3,2,0,6,0]

for i in range(len(arr)):
    if arr[i]==0:
        arr.append(arr[i])
        arr.remove(arr[i])

print(arr)