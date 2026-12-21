import matplotlib.pyplot as plt
from numpy import loadtxt

data = loadtxt('chapter_03/circular.txt',float)

'''data= [[1,2,3],
       [4,5,6]]'''

plt.imshow(data)
plt.xlabel('X axis')
plt.ylabel('Y axis')
plt.title('Density plot')

'''so far the graph shown will be such that every point represents a particular value of the array (?)...i.e [0,0] refers to
 the values in the 0th row and oth column...so basically the y axis values increase as we go towards the origin and the plot i
 somewhat like(y,x) 
'''
#extent[x_min,x_max,y_min,y_max] basically kinda like streching the ruler out (no changes made to the actual values...the aspect ratio is changed)
plt.imshow(data,origin='lower',extent=[0,10,0,5])
#incase the aspect ratio needs to be fixed by us we just need to add aspect =2.0 (for example) in the plt.imshow() argument
#aspect = auto chooses an aspect ratio that fixes the shape of the initial curve
'''inverst the y axis problem'''
#dark blue in the plot refers to the lowest value and yellow to the highest

plt.colorbar()
#makes the plot grayscale

plt.show()