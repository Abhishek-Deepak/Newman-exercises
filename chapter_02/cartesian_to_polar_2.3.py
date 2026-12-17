from math import atan2,pi,sqrt
x=float(input("Enter x coordinate:"))
y=float(input("Enter y coordinate:"))
r= sqrt(x**2+y**2)
t=atan2(y,x)*180/pi
print("the r value is:",r,"and the theta value is",t,'degrees.')
