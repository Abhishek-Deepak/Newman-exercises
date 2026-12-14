from math import sqrt
hcut=1.054e-34
m=9.11e-31
E=float(input("Enter the energy of the particle in eV:"))*1.6e-19
V=float(input("Enter the value of the potential step in eV:"))*1.6e-19
if E<V:
    print("no transmission occurs (the wave exponentially decays in the wall)and hence T=0 and R=1")
else:
    k1=sqrt(2*m*E)/hcut
    k2=sqrt(2*m*(E-V))/hcut
    T=4*k1*k2/((k1+k2)**2)
    R=((k1-k2)/(k1+k2))**2
    print("the transmission probability is",T,"and the reflection probability is",R)