name = 'SachiNTha'

print(name)
print(name[1])
print(name.upper())
print(name.lower())
print(name.title()) #hama wrod ekema first ekacaptial
print(name.capitalize()) #String eke first letter withrak capital

# find() and index()

print(name.find('h')) #inde eka print karanna 

print(name.find('a'))

print(name.find('a',3,9))

print(name.rfind('i')) #check from right side

print(name.index('i',0))

'''
Alignment
'''

print('\n______________\n')

name = 'Apple Go'

print(name.center(20))

print(name.ljust(20)) #left ekata justify

print(name.rjust(20))

print(name.center(20,"-"))
print(name.ljust(20,"-")) 
print(name.rjust(20,"-"))

name2 = '    Apple Go   '

print(name2)
print(name2.strip())
print(name2.lstrip())
print(name2.rstrip())

name2 = '-----Apple Go----'

print(name2)
print(name2.strip('-'))
print(name2.lstrip('-'))
print(name2.rstrip('-'))

