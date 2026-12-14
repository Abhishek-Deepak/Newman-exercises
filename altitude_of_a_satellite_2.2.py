G=6.67e-11
R=6371e3
M=5.97e24
T=float(input('time period of orbit in hours:'))*3600
h=(G*M*T**2/(4*3.14*3.14))**(1/3)-R
print('the altitude above the surface is',h,'meters')