
# Count the frequency of elements in an array and print the count.

arr = [1,2,2,3,3]
count = 0
for i in range(len(arr)):
    count+=1
print(count)


# Count the frequency of each element in the array and store it in a dictionary.
#  Also, create a set of unique elements from the array.
arr = [2,2,2,3,3]
my_set = set()
freq={}
for i in range(len(arr)):
    my_set.add(arr[i])
    freq[arr[i]] = freq.get(arr[i], 0) + 1
print(freq)
print(my_set)
# 2nd largest val 
print("2nd largest val",list(set(arr))[-2])


#  find how many times a specific element appears in the array.
arr = [1,2,2,3,3]

for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i] == arr[j]:
            print(arr[i], "appears", arr.count(arr[i]), "times")


#  reverse an array
arr = [1,2,3,4,5]
for i in reversed(arr):
    print(i, end=" ")


print("\n",arr[::-1])

#  find max and min
print(max(arr)," ",min(arr))

#  sum an arr
sum=0
for i in range(len(arr)):
    sum = sum+arr[i]
print(sum)

#  sort 
arr.sort(reverse=True)
print(arr)