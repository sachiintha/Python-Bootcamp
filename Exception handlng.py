
try:
    a = int(input('Enter first no : '))
    b = int(input('Enter second no : '))
    print(a/b)

except ZeroDivisionError as z:
    print('Zero division error ',z)

except ValueError as v:
    print('ValueError error ',v)

except Exception as e:
    print('Something went wrong ',e)

finally:
    print('Bye')