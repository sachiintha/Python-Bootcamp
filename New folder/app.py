'''
import calculator

print(type(calculator))
calculator.add(2,5)'''

import package1
from calculator import add as addnum
from calculator import subs
from sum_text import add as addtxt
import time 

#print(type(addnum.add))
addnum(2,5)
addtxt('Hello',' Good')
subs(50,45)

package1.func1()
package1.func2() 