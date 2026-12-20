import matplotlib.pyplot as plt
from numpy import loadtxt,sum

data = loadtxt('chapter_03/sunspots.txt',float)
xvalues = data[:,0]
yvalues = data[:,1]
plt.xlabel('months')
plt.ylabel('number of sunspots')
plt.plot(xvalues,yvalues,'r')

Y=[]
r = int(input('Enter the range:'))
for k in range(r,3000-r):
    Y.append((1/(2*r+1))*sum(data[k-r:k+r+1,1]))
plt.plot(Y,'k-')
plt.title('Number of sunspots against months')
plt.show()

''' (b) part asks us to change the input such that only the first 1000 values are taken..
changes made are:
xvalues = data[0:1000,0]
yvalues = data[0:1000,1]
'''


'''(c) part is included in the proper code as well'''