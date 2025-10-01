import numpy as np
import matplotlib.pyplot as plt
import math

def f1(x,y,z):
    y1=x=y-z
    return y1

def f2(x,y,z):
    z1=x-y+z
    return z1

def rk4(x0,y0,z0,h,n):
    x=[x0]
    y=[y0]
    z=[z0]

    for i in range(n):
        k1=h*f1(x[i],y[i],z[i])
        l1=h*f2(x[i],y[i],z[i])
        k2=h*f1(x[i]+h/2,y[i]+k1/2,z[i]+l1/2)
        l2=h*f2(x[i]+h/2,y[i]+k1/2,z[i]+l1/2)
        k3=h*f1(x[i]+h/2,y[i]+k2/2,z[i]+l2/2)
        l3=h*f2(x[i]+h/2,y[i]+k2/2,z[i]+l2/2)
        k4=h*f1(x[i]+h,y[i]+k3,z[i]+l3)
        l4=h*f2(x[i]+h,y[i]+k3,z[i]+l3)
        k=(k1+2*k2+2*k3+k4)/6
        l=(l1+2*l2+2*l3+l4)/6

        yn=y[i]+k
        zn=z[i]+l
        xn=x[i]+h

        x.append(xn)
        y.append(yn)
        z.append(zn)

    return x,y,z
x0=0
y0=1
z0=0
h=0.1
n=50
x,y,z=rk4(x0,y0,z0,h,n)

x=np.array(x)

def exact_y(x):
    return 0.5+1.5*np.exp(2*x)+x-1
def exact_z(x):
    return 0.5-1.5*np.exp(2*x)+x+1

ey=exact_y(x)
ez=exact_z(x)

plt.plot(x,y,"r--",label="y=f(x)")
plt.plot(x,z,"b:",label="z=f(x)")
plt.plot(x,ey,"r*-",ms=4,label="exact y(x)")
plt.plot(x,ez,"bo-",ms=4,label="exact z(x)")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.title("080BEL024")
plt.show()
        