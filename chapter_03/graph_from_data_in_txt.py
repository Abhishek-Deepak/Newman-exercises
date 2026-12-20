from numpy import loadtxt
import matplotlib.pyplot as plt
data = loadtxt('chapter_03/value.txt',float)
print(data.shape)
x = data[:,0]
y = data[:,1]
plt.plot(x,y)
plt.show()
