#Read mode 
x = open('test.txt','r') # r --> open karana mode eka 
print(x.read())
x.close()

# Write mode
y = open('test.txt','w')
y.write('Hello world')
y.close()

# Append mode 
a = open('test.txt','a')
a.write('\nSachintha')
a.close()

# Create a file
c = open('hello.txt','w')
c.write('Helloo')
c.close()

# Image open 
i = open('image.jpg','rb')
print(i.read())

###################### OS MODULE ###################

import os
os.rename('hello.txt','new.txt')
os.remove('new.txt')
print(os.path.exists('test.txt'))
print(os.path.abspath('test.txt'))
print(os.path.getsize('test.txt'))