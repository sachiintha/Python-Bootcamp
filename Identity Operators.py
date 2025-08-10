x = 10
y = 10
z = 8

# IS operator is used check memory address
# of a 2 values 

print(x is y)
print(x is z)
print(x is not z)
print(x is not y)


print("ID = ",id(x))
print("ID = ",id(y))
print("ID = ",id(z))

a = [2,4,6]
b = [2,4,6]

print(a==b)
print(a is b)