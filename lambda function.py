def area(x):
    return x*x


print(area(5))


area = lambda x : x*x


print(area(5))



area = lambda x,y : 2*(x+y)


print(area(5,2))


def apple(unit_price):
    return (lambda number_of_apples : number_of_apples * unit_price)

x = apple(50)
print(x(8))