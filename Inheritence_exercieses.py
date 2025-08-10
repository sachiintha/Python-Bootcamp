#### Super Function

class Parent:
    def func1(self):
        print("Hello")

class Child(Parent):

    def func2(self):
        super().func1()
        print('Welcome')

myObj = Child()
myObj.func2()

######### Method overriding 

class Parent:
    def func1(self):
        print("Hello")

class Child(Parent):

    def func2(self):
        
        print('Welcome')

    def func1(self):
        print('Hi')
    

myObj = Child()
myObj.func1()


####################################################

class Fruit:

    number_of_items = None
    unit_price = None

    def set_value(self,x,y):

        self.number_of_items = x
        self.unit_price = y

class Apple(Fruit):
    def price(self):
        print('For apple ' ,self.number_of_items * self.unit_price)

class Orange(Fruit):
    def price(self):
        print('For Orange ' ,self.number_of_items * self.unit_price)

class Grapes(Fruit):
    def price(self):
        print('For Grapes ' ,self.number_of_items * self.unit_price)


myobj1 = Apple()
myobj2 = Orange()
myObj3  = Grapes()

myobj1.set_value(12,40)
myobj2.set_value(8,30)
myObj3.set_value(40,40)

myobj1.price()
myobj2.price()
myObj3.price()