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
x=np.array([50,70,100,120])
y=np.array([12,15,21,25])
n=len(x)

A,B=linear(n,x,y)

a,b=np.linalg.solve(A,B)
X=np.linspace(min(x),max(x),20)
Y=a+b*X

plt.scatter(x,y,color="red",label="scattered points")
plt.plot(X,Y,"b",label="fitted curve")
plt.xlabel("x")
plt.ylabel("Y")
plt.title("080bel024")
plt.legend()
plt.grid(True)
plt.show()