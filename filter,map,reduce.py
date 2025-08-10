number = [1,2,3,4,5,6,7,8]

def even(x):
    return x % 2 == 0
    

y = list(filter(even,number))

print(y)