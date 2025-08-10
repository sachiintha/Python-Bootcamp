class Phone1:   # Parent Class

    def feature1(self):
        print("Camera")

class Phone3(Phone1):

    def feature3(self):
        print("Bluetoot")

class Phone2(Phone3):   #Inheritence

    def feature2(self):
        print("Internet")


phn1 = Phone2()
phn1.feature2()
phn1.feature1()
phn1.feature3()



