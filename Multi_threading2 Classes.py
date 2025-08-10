from threading import*
from time import sleep

class A(Thread):
    def run(self):
        for i in range(5):
            print('Hello',current_thread().getName())
            sleep(1)

class B(Thread):
    def run(self):
        for i in range(5):
            print('Welcome',current_thread().getName())
            sleep(1)

a = A()
a.start()

sleep(0.2)


b = B()
b.start()
sleep(0.2)

a.join()
b.join()

print('Bye',current_thread().getName())