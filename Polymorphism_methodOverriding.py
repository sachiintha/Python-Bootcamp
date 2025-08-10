class Parent:

    x = 40

    def func(self):
        print('Hello')

class Child(Parent):
    def func(self):
        print('Hi')


myObj = Child()
print(myObj.func())




