class myit:
    def __init__(self):
        self.y=2

    def __iter__(self):
        return self 
    
    def __next__(self):
        value = self.y
        self.y+=2
        return value
    
myObj = myit()
itr = iter(myObj)
print(next(itr))