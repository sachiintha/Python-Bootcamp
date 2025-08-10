def functionName(arg1):
    print(arg1)


functionName("hello")

print('\n********************************\n')

def sum(num1,num2):
    print(num1+num2)


sum(5,10)

print('\n********************************\n')

def sum(num1,num2):
    return num1+num2


print(sum(5,10))

print('\n********************************\n')

def peri(length,width):
    perimeter = 2*(length+width)
    area = length*width
    print("perimeter ",perimeter)
    print("area ",area)

peri(4,8)
peri(8,8)
