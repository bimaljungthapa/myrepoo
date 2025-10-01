import numpy as np
import matplotlib.pyplot as plt

def poly(d,x,y):
    
    A=np.zeros((d+1,d+1))
    B=np.zeros(d+1)

    for i in range(d+1):
        for j in range(d+1):
            A[i][j]=np.sum(x**(i+j))

    for i in range(d+1):
        B[i]=np.sum((x**i)*y)

    return A,B

d=4
x = np.array([1,2,3,5,6,7,8,9,10,12,13,14,15,16,18,19,21,22])
y = np.array([100,90,80,60,60,55,60,65,70,70,75,76,78,79,90,99,99,100])

A,B=poly(d,x,y)
coeff=np.linalg.solve(A,B)

X=np.linspace(min(x),max(x),20)
Y=np.zeros_like(X)   # shape similar to x
for  i in range(d+1):
    Y+=coeff[i]*X**i


     
plt.scatter(x,y,color="red",label="scattered points")
plt.plot(X,Y,"b",label="fitted curve")
plt.xlabel("x")
plt.ylabel("Y")
plt.title("080bel024")
plt.legend()
plt.grid(True)
plt.show()