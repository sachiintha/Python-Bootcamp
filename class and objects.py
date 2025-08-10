class Phone:
    #pass  #skipp karanna

    def say(self,name):
        self.x = name
        print('Hello '+name)


phone1 = Phone()

phone1.say('Nokia')
print(phone1.x)
phone1.x = 'apple'
print(phone1.x) 

phone2 = Phone()
phone2.say('samsung')