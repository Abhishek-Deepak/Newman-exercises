from math import sqrt
c=3e8
x=float(input('Enter distance to planet in light years:'))
v=float(input('enter fraction of speed of light the rocket travels in:'))
v_=v*c 
if v_>=c:   # at v=c we get t_Rocket to be zero as this is a physically impossible...
    print('Error. nothing can exceed (or be equal to) the speed of light')
else:
    t_Earth=x/v
    t_Rocket=sqrt(1-v_**2/c**2)*t_Earth
    print('according to Earths reference frame, time taken is',t_Earth)
    print("according to the rockets reference frame, time taken is",t_Rocket)
