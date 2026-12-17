from math import exp
from numpy import loadtxt,log

#mean value
values=loadtxt('values.txt',float)
mean= sum(values)/len(values)
print(mean)

#mean square
means=sum(values*values)/len(values)
print(means)

#geometric mean
geo = exp(sum(log(values))/len(values))
print(geo)

## this is for 1D arrays only..for 2D arrays idt len and other stuff would work
