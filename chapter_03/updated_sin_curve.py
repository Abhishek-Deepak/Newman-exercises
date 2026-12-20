from math import sin
from numpy import linspace
import matplotlib.pyplot as plt

xvalue = []
yvalue = []
for x in linspace(0,10,100):
    xvalue.append(x)
    yvalue.append(sin(x))

plt.plot(xvalue,yvalue)
plt.ylim(-1.2,1.2)
plt.xlabel('x axis')
plt.ylabel('sin(x)')
plt.show()
