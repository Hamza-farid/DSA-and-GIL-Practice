arr = [1, -2, 3, -4, 5]
pos = 0
pos_num = []
neg = 0
neg_num = []
for i in range(len(arr)):
    if arr[i] > 0:
        pos += 1
        pos_num.append(arr[i])
    elif arr[i] < 0:
        neg += 1
        neg_num.append(arr[i])

print("Positive numbers:", pos)
print("Negative numbers:", neg)
print("Positive numbers in the array:", pos_num)
print("Negative numbers in the array:", neg_num)