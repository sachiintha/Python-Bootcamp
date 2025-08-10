from abc import ABC, abstractclassmethod

class Phone(ABC):
    @abstractclassmethod
    def func(self):
        pass

class Samsung(Phone):
    def func():
        pass

obj = Samsung()

