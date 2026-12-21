import matplotlib.pyplot as plt
from math import sin , sqrt, pi
from numpy import zeros

spacing = 100/500

ht = zeros((501,501))

for x in range(0,501):
    for y in range(0,501):

        x_cm = x * spacing
        y_cm = y * spacing
        k = 2 * pi/ 5
        A = 1

        r1 = sqrt((x_cm-40)**2 + (y_cm-40)**2)
        r2 = sqrt((x_cm-60)**2 +(y_cm-60)**2)

        ht[x,y] = A * sin(k*r1) + A * sin(k*r2)

plt.imshow(ht,origin ='lower', extent = [0,100,0,100])
plt.colorbar()
plt.gray()
plt.show()