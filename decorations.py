def divide(a,b):
    if b==0:
        a,b = b,a
    return a/b


print(divide(5,0))

print('\n------------------decoraters-------------------\n')

def new(func):
    def inside(a,b):
        if b==0:
            a,b = b,a
        return func(a,b)
    return inside 

@new 
def divide(a,b):
    if b==0:
        a,b = b,a
    return a/b

divide = new(divide)

print(divide(5,0))