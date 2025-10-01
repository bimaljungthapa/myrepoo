import numpy as np
import matplotlib.pyplot as plt
import math

def linear(n,x,y):
    x_sum=np.sum(x)
    y_sum=np.sum(y)
    sum_xsq=np.sum(x**2)
    sum_xy=np.sum(x*y)

    
    A=np.array([[n,x_sum],[x_sum,sum_xsq]])
    B=np.array([y_sum,sum_xy])

    return A,B
x = np.array([1, 2, 3, 4, 5])
y = np.array([2.7, 7.4, 20.1, 54.6, 148.4])
ln_y=np.log(y)
n=len(x)

A,B=linear(n,x,ln_y)

ln_a,b=np.linalg.solve(A,B)
a=np.exp(ln_a)

X=np.linspace(min(x),max(x),20)
Y=a*np.exp(b*X)


plt.scatter(x,y,color="red",label="scattered points")
plt.plot(X,Y,"b",label="fitted curve")
plt.xlabel("x")
plt.ylabel("Y")
plt.title("080bel024")
plt.legend()
plt.grid(True)
plt.show()