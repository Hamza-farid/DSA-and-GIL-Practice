arr = [2,2,2,3,3]
freq={}
for i in range(len(arr)):
    freq[arr[i]] = freq.get(arr[i], 0) + 1
print(freq)
