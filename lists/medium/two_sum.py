arr = [2,7,11,15,5,4]
target = 9

for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i]+arr[j]==target:
            print(i,j)
            print(arr[i],"+",arr[j],"=",target)