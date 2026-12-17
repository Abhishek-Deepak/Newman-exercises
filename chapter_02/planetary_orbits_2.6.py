from math import sqrt,pi
G=6.673e-11
M=1.9891e30
l1=float(input("enter perihelion distance in meters:"))
v1=float(input("Enter perihelion velocity in m/s:"))
v2=(((2*G*M/(v1*l1))) - sqrt((2*G*M/(v1*l1))**2 + 4* (v1**2 - (2*G*M)/l1)))/2
l2=l1*v1/v2
a=0.5*(l1+l2)
b=sqrt(l1*l2)
T=2*pi*a*b/(l1*v1)
ec=(l2-l1)/(l2+l1)
print('The value of v2 is',v2,'m/s and the value of l2 is',l2,'m')
print("The Orbital period is",T)
print("The Orbital eccentricity is",ec)