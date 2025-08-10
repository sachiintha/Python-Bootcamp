lst1 = []
lst2 = list()

print(type(lst1))
print(type(lst2))

lst1 = [20, 30, 10, 50]
lst2 = list((12, 43, 67, 89))

print(lst1)
print(lst2)

my_lst = ['kamal',20,'kandy',False,20]

# |0|1|2|3|4|

print(my_lst[0])
print(my_lst[-5])
print(my_lst)
print(my_lst[:])
print(my_lst[2:])
print(my_lst[2:4])
print(my_lst[:3])

print(my_lst[:3:2]) #ekak ara ekak



my_lst = ['kamal',20,'kandy',False,20,[4,5,6]]


print(my_lst[5][0])


print(my_lst[0][2])


'''

List ---> Mutable data type

    run time eke data wenas karana puluwan

'''
my_lst = ['kamal',20,'kandy',False,20]

print(my_lst[2])

my_lst[2] = 'Colombo'

print(my_lst)

#   Append

my_lst2 = ['kamal',20,'kandy',False,20]

my_lst2.append("saman")

print(my_lst2)

# last eketa append wenawa, list pitin


my_lst2.extend(["Saman","Amal",56.789])
print(my_lst2)


# insert, one thanata insert karanna puluwan

my_lst2.insert(2,'Hello')

print(my_lst2)
 

# POP awasana element eka remove karanawa.
# Onnan one karan index eka denna puluwan

my_lst2.pop(2)

print(my_lst2)
 
 # remove
 # Value eka illnawa

my_lst2.remove('kamal')
my_lst2.remove(20)
print(my_lst2)

#list ekema clear 

print(len(my_lst2))

print(my_lst2.index(20))

print(my_lst2.count(20))