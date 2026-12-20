import matplotlib.pyplot as plt
from math import sin,cos,pi 
x=[]
y=[]
for t in range (0,361):
    theta = t * pi/180
    x.append(2 * cos(theta) + cos(2 * theta))
    y.append(2 * sin(theta) - sin(2 * theta))
plt.plot(x,y)
plt.show()