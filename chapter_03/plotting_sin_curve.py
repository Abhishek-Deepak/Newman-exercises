import matplotlib.pyplot as plt
from numpy import linspace,sin
X = linspace(0,10,100)
y = sin(X)
plt.plot(X,y)
plt.show()