import matplotlib.pyplot as plt
from numpy import loadtxt
values = loadtxt('chapter_03/stars.txt',float)
x = values[:,0]
y = values[:,1]
plt.scatter(x,y,s=5)
plt.xlabel("Temperature")
plt.ylabel("Magnitude")
plt.title('HR diagram')
plt.xlim(13000,0)
plt.ylim(20,-5)

plt.show()
