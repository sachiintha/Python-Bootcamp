tpl1 = ()
tpl2 = tuple()


print(type(tpl1))
print(type(tpl2))


tpl1 = (23, 54, 65, 76)
tpl2 = tuple((23, 54, 65, 87))

print(tpl1)
print(tpl2)
print(type(tpl1))
print(type(tpl2))

print(tpl1[1])


#For last one

print(tpl1[-1])

print(tpl1[1:])

print(tpl1[1:-1])


# Tupple walata data dd karanna ba

print(tpl1.count(23))


tpl1 = (23, 23, 23,54, 65, 76)
print(tpl1.count(23))


print(tpl1.index(23))

lst = [45, 55, 65]
print(type(lst))

tpl3 = tuple(lst)

print(tpl3)