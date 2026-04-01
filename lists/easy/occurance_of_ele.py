#  find how many times a specific element appears in the array.
arr = [1,2,2,3,3]

for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i] == arr[j]:
            print(arr[i], "appears", arr.count(arr[i]), "times")
