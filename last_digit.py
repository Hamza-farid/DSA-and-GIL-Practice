x = 5432

for i in range (len(str(x))):
    id = x%10
    print(id)
    num = x//10
    x = num
    