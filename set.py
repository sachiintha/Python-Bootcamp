lst1 = ['kamal', 20, 'Jaffna', False, 20]

tpl1 = ('kamal', 20, 'Jaffna', False, 20)

set1 = {'kamal', 20, 'Jaffna', False, 20}
# Duplicate values eka sayaraai display wenne 


print(set1)
print(type(set1))

set2 = set(lst1)
print(set2)

set1.add('Amal')
print(set1)

set1.remove('kamal')
print(set1)

a = {1,2,3,5,7}
b = {5,7,9,10,11}

print(a.union(b))
print(b.union(a))

print(a.intersection(b))
print(b.intersection(a))


print(a.difference(b))
print(b.difference(a))

a = {1,2,3,5,7}
a.add('Amal')
a.update(('Amal','saman'))

print(a)


a.update(['Amal','saman'])
a.remove(2)
a.discard(3) #nathi value ekak unath denna puluwan
print(a)


a.pop() # Auto values remove karanawa
print(a)

a.clear() # Auto okkoma values remove karanawa
print(a)