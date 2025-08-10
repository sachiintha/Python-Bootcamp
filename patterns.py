n = 10

for i in range(n):
    for i in range(i+1):
        print('* ',end='')
    print()

print('\n----------------------------------------\n')

n = 10

for i in range(n):
    for j in range(n-i):
        print('*',end=' ')
    print()

print('\n----------------------------------------\n')

n = 5

for i in range(n):
    for j in range(n-i-1):
        print('  ',end='')
    for k in range(2*i+1):
        print('* ',end='')
    print()