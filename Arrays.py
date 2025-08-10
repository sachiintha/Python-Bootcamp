from array import *
x = array('i',[2,-3,4,5,6])

print(x)
print(x[2])
print(x[0:3])

x.append(9)
x.extend([9,10])
x.insert(2,6)
print(x)

x.pop()
print(x)

x.pop(0)
print(x)

x.remove(-3)
print(x)


x = array('i',[2,-3,4,5,6])
y = array('i',[7,6,5,4,3])

z = x+y

print(z)

i = 0
for i in range(len(x)):
    print(x[i])
    i = i+1

