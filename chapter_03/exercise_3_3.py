#scanning tunnelling microscope :P
import matplotlib.pyplot as plt
from numpy import loadtxt

data = loadtxt('chapter_03/stm.txt', float)
plt.imshow(data, origin ='lower', )
plt.xlabel("X (arbitrary units)")
plt.ylabel('Y (arbitrary units)')
plt.title('Structure of Silicon via STM')
plt.hot()
plt.colorbar(label = 'height')
plt.show()