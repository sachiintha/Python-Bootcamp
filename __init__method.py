class Student:
    name = 'Kamal'
    age = 28


student1 = Student()
print(student1.name)

student2 = Student()
student2.name = 'Amal'
print(student2.name)


print('\n  __init__ method \n')


class Student:
    def __init__(self,name,age):     # Call karanna baa
        self.name = name
        self.age = age



st1 = Student('kamal',22)  #Init method eke auto run wenawa
std2 = Student('amal',25)


print(st1.name)

print(st1.age)

print(std2.name)
print(std2.age)

