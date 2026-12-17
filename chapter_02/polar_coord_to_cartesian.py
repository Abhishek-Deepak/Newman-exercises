from math import sin,cos,pi
r=float(input('enter r value:'))
t=float(input('theta value in degrees:'))
theta= t*pi/180
x=r*cos(theta)
y=r*sin(theta)
print("the corresponding cartesian coordinates are:", (x,y))