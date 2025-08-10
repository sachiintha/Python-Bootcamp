def test():

    yield 4     #   Generator 

y = test()
print(next(y))