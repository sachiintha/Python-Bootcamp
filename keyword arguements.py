print('\n------------Keyword Arguements-----------------\n')


def student_info(name,age,grade):
    print(f'My name is {name}. My age is {age}. I am in {grade}')

student_info(age=20,name='kamal',grade=12)


print('\n------------Defualt Arguements-----------------\n')

def student_info(name,age=15):
    print(f'My name is {name}. My age is {age}.')

student_info('kamal')


print('\n------------variable length Arguements-----------------\n')

def total_marks(*args):
    total = 0
    for mark in args:
        total = total + mark
    print(total)

total_marks(87, 56, 77)

print('\n-----------------------------------------\n')

def total_marks(**kwargs):

    total = 0
    for subject, marks in kwargs.items():
        
        total = total + marks
    print(total)
        
total_marks(maths=87, science=56, english=77)

# key-value dammama dictionary widiata arguement yanne

