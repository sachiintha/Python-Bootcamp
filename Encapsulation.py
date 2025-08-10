# Private --> __issarahin

class myClass:
    x = 10
    __Y = 20;


    def disp(self):
        return self.__Y


cls1 = myClass()

print(cls1.x)
print(cls1.disp())


print('\n Private Methods \n')

class myClass2:
    def meth1(self):
        print("Helllo")
        self.__meth2()

    def __meth2(self):
        print("Wellcome")

myobj = myClass2()
myobj.meth1()


################################################################
print('\n Private Methods and class \n')

class phone:
    name = 'apple'
    __no = 5

    def call(self):
        print("Hello")

    def ___text(self):
        print('Hiii')

phn1 = phone()

print(phn1.name)
phn1.call()
################################################################

print('\n Private Methods and class \n')

class phone:
    name = 'apple'
    __no = 5

    def call(self):
        print("Hello")

    def ___text(self):
        print('Hiii')

    def disp(self):
        x= self.___text
        print(x)
        return self.__no 
        
        

phn1 = phone()

print(phn1.name)
phn1.call()
print(phn1.disp())
