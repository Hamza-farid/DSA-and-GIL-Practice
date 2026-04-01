arr = [2,3,1,5,4,4]
my_set = set()

for i in range(len(arr)):
    my_set.add(arr[i])

print(my_set)
print(list(my_set)[-2])