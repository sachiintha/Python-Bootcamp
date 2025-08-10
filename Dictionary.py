ddict1 = { 'name':'kamal',
          'age':20,
          'city':'Malabe',
          'is_married':False}

students = {80:'kamal', 81:'saman',82:'sunil'}

print(ddict1)
print(type(ddict1))

print(ddict1['age'])
print(ddict1['name'])

ddict1['name'] = 'Amal'
print(ddict1)
print(ddict1['name'])

ddict1['car'] = 'Toyota'
print(ddict1)

ddict1.update({'hight':45, 'weight':50.5})
print(ddict1)

print(ddict1['name'])
print(ddict1.get('name'))

del ddict1['name']
print(ddict1)

ddict1.pop('hight')
print(ddict1)

