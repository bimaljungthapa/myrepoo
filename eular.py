import numpy as np
import matplotlib.pyplot as  plt
import math

def fun(x,y):
    return -2*y

def eular(x0,y0,xn,n):
    h = (xn-x0)/n
    xs=np.linspace(x0,xn,n+1)
    ys=[y0]

    for i in range(n):
        y=ys[i] + h* fun(xs[i],ys[i])
        ys.append(y)
    print(xs)
    print(ys)    
    return xs, ys

def rk2(x0, y0, xn, n):
    h = (xn - x0) / n
    xs = np.linspace(x0, xn, n + 1)
    yk2 = [y0]
    for i in range(n):
        k1 = h * fun(xs[i], yk2[i])
        k2 = h * fun(xs[i] + h, yk2[i] + k1)
        y1 = yk2[i] + 0.5 * (k1 + k2)
        yk2.append(y1)
    return xs, yk2

def rk4(x0,y0,xn,n):
    h = (xn - x0) / n
    xs = np.linspace(x0, xn, n + 1)
    yk4 = [y0]
    for i in range(n):
        k1 = h * fun(xs[i], yk4[i])
        k2 = h * fun(xs[i] + h/2, yk4[i] + k1/2)
        k3 = h * fun(xs[i] + h/2, yk4[i] + k2/2)
        k4 = h * fun(xs[i] + h, yk4[i]+ k3)

        y = yk4[i] + (k1 + 2*k2 + 2*k3 + k4) / 6
        yk4.append(y)
    return xs, yk4


x0=0
y0=4
xn=1
n=10   

xs,ys = eular(x0,y0,xn,n)
xs,yk2=rk2(x0,y0,xn,n)
xs,yk4=rk4(x0,y0,xn,n)

#plotting the graph
#actual solution computing the exact solution
ex = [y0 *math.exp(-2*x) for x in xs]

plt.plot(xs,ex,'r-o',label="Exact solution")
plt.plot(xs,ys,"b-o",label="eular solution")
plt.plot(xs,yk2,"g--",label="rks solution")
plt.plot(xs,yk4,"y",label='rk4 solution')

plt.xlabel("x")
plt.ylabel("y")
plt.title("Bimal Thapa 080bel024")
plt.legend()
plt.grid(True)
plt.show()
