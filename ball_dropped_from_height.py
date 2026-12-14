h=float(input("enter height ball is being dropped by in meters:"))
t=float(input("enter time since ball is dropped in seconds:"))
s=1/2*9.8*t**2
if h-s>=0:
    print("ball is ",h-s, "meters from the ground")
else:
    print("ball is already at ground level")